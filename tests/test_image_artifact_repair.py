"""Protect clean text, repair known injected halos, and bound safe CLI output."""

import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/workflow/image-artifact-repair/scripts/artifacts.py'
SPEC = importlib.util.spec_from_file_location('image_artifacts', SCRIPT)
HELPER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(HELPER)

COLORS = [((242, 226, 202), (20, 20, 20)), ((218, 234, 246), (20, 20, 20)),
          ((242, 226, 202), (112, 32, 58)), ((218, 234, 246), (112, 32, 58)),
          ((19, 40, 68), (245, 245, 245)), ((19, 40, 68), (245, 230, 170))]


def fixture(background, ink, linear=False):
    # Pillow's bundled font avoids relying on a developer machine's font paths.
    mask = Image.new('L', (960, 640))
    draw = ImageDraw.Draw(mask)
    font = ImageFont.load_default(size=40)
    for row in range(40, 600, 120):
        draw.text((40, row), 'Library notice: open at nine.', fill=255, font=font)
        draw.text((40, row + 42), 'Please return borrowed books.', fill=255, font=font)
    alpha = np.asarray(mask.resize((480, 320), Image.Resampling.BOX), dtype=float) / 255
    b, f = np.array(background, dtype=float), np.array(ink, dtype=float)
    if linear:
        def decode(v):
            v = v / 255
            return np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4)
        blend = decode(b) + alpha[..., None] * (decode(f) - decode(b))
        pixels = 255 * np.where(blend <= .0031308, 12.92 * blend, 1.055 * np.maximum(blend, 0) ** (1 / 2.4) - .055)
    else:
        pixels = b + alpha[..., None] * (f - b)
    return Image.fromarray(np.rint(pixels).astype(np.uint8)), alpha


def damage(clean, alpha, background, ink):
    # Defect placement uses blurred ink, while the clean reference remains known.
    halo = gaussian_filter((alpha > .5).astype(float), 2.2) * (alpha == 0)
    halo /= halo.max()
    outward = np.array(background, dtype=float) - np.array(ink, dtype=float)
    outward /= np.max(np.abs(outward))
    noise = halo[..., None] * outward * 24
    return Image.fromarray(np.rint(np.clip(np.asarray(clean, dtype=float) + noise, 0, 255)).astype(np.uint8))


class ImageArtifactRepairTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def call(self, *args):
        run = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)
        self.assertEqual(run.stderr, '')
        self.assertLessEqual(len(run.stdout), 4000)
        return run.returncode, json.loads(run.stdout)

    def test_clean_dark_light_and_colored_antialiasing_is_unchanged(self):
        for background, ink in COLORS:
            for linear in (False, True):
                for method in ('projection', 'flat'):
                    with self.subTest(background=background, ink=ink, linear=linear, method=method):
                        clean, _ = fixture(background, ink, linear)
                        repaired, candidates, _ = HELPER.process(clean, (0, 0, *clean.size), method=method)
                        self.assertFalse(candidates.any())
                        np.testing.assert_array_equal(repaired, np.asarray(clean))

    def test_known_halos_move_toward_clean_reference_without_changing_text(self):
        for background, ink in COLORS:
            with self.subTest(background=background, ink=ink):
                clean, alpha = fixture(background, ink)
                damaged = damage(clean, alpha, background, ink)
                before = np.asarray(damaged, dtype=float)
                expected = np.asarray(clean, dtype=float)
                repaired, candidates, report = HELPER.process(damaged, (0, 0, *clean.size))
                self.assertTrue(candidates.any())
                background_pixels = alpha == 0
                old_error = np.mean((before[background_pixels] - expected[background_pixels]) ** 2)
                new_error = np.mean((repaired[background_pixels].astype(float) - expected[background_pixels]) ** 2)
                self.assertLess(new_error, old_error * .6)
                np.testing.assert_array_equal(repaired[alpha > 0], before[alpha > 0])
                self.assertEqual(report['protected_changed_pixels'], 0)

    def test_first_pixel_halo_is_repaired_and_included_in_measurements(self):
        background, ink = COLORS[0]
        clean, alpha = fixture(background, ink)
        solid = alpha >= .5
        adjacent = np.zeros(alpha.shape, dtype=bool)
        adjacent[1:] |= solid[:-1]
        adjacent[:-1] |= solid[1:]
        adjacent[:, 1:] |= solid[:, :-1]
        adjacent[:, :-1] |= solid[:, 1:]
        contaminated = adjacent & (alpha == 0)
        source = np.asarray(clean).copy()
        source[contaminated] = np.minimum(np.array(background) + 14, 255)
        repaired, _, report = HELPER.process(Image.fromarray(source), (0, 0, *clean.size))
        before_error = np.mean((source[contaminated].astype(float) - np.array(background)) ** 2)
        after_error = np.mean((repaired[contaminated].astype(float) - np.array(background)) ** 2)
        self.assertLess(after_error, before_error * .1)
        self.assertGreater(report['before']['first_pixel_ring']['above_threshold_pct'], 0)
        self.assertLess(report['after']['first_pixel_ring']['above_threshold_pct'], report['before']['first_pixel_ring']['above_threshold_pct'])
        np.testing.assert_array_equal(repaired[alpha > 0], source[alpha > 0])

    def test_flat_mode_repairs_wide_ink_like_mottling_against_known_background(self):
        for background, ink in (COLORS[0], COLORS[-1]):
            with self.subTest(background=background):
                clean, alpha = fixture(background, ink)
                yy, xx = np.indices(alpha.shape)
                blotches = (np.sin(xx / 13) > .4) & (np.cos(yy / 11) > .4) & (alpha == 0)
                source = np.asarray(clean).copy()
                source[blotches] = np.rint(np.array(background) * .95 + np.array(ink) * .05)
                restored, _, _ = HELPER.process(Image.fromarray(source), (0, 0, *clean.size), method='flat')
                expected = np.asarray(clean, dtype=float)
                background_pixels = alpha == 0
                old_error = np.mean((source[background_pixels].astype(float) - expected[background_pixels]) ** 2)
                new_error = np.mean((restored[background_pixels].astype(float) - expected[background_pixels]) ** 2)
                self.assertLess(new_error, old_error * .2)
                np.testing.assert_array_equal(restored[alpha > 0], source[alpha > 0])

    def test_ink_like_faint_marks_remain_ambiguous(self):
        background, ink = COLORS[0]
        clean, alpha = fixture(background, ink)
        a = np.asarray(clean).copy()
        faded = np.rint(np.array(background) * .96 + np.array(ink) * .04).astype(np.uint8)
        # A faint mark with a valid ink/background mixture is not proof of a defect.
        a[(alpha == 0) & (gaussian_filter((alpha > .5).astype(float), 2) > .05)] = faded
        repaired, _, _ = HELPER.process(Image.fromarray(a), (0, 0, *clean.size), background=np.array(background, dtype=float), ink=np.array(ink, dtype=float))
        np.testing.assert_array_equal(repaired, a)

    def test_cli_masks_roi_alpha_source_and_existing_output_are_preserved(self):
        background, ink = COLORS[0]
        clean, alpha = fixture(background, ink)
        damaged = damage(clean, alpha, background, ink).convert('RGBA')
        source_array = np.asarray(damaged).copy()
        source_array[:10, :, 3] = 0
        source = self.root / 'source.png'
        Image.fromarray(source_array).save(source)
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        edit = Image.new('L', damaged.size, 255)
        ImageDraw.Draw(edit).rectangle((400, 0, 480, 320), fill=0)
        protect = Image.new('L', damaged.size)
        ImageDraw.Draw(protect).rectangle((0, 0, 200, 320), fill=255)
        edit.save(self.root / 'edit.png')
        protect.save(self.root / 'protect.png')
        output = self.root / 'repaired'
        code, result = self.call('repair', source, '--out-dir', output, '--roi', 20, 20, 440, 280,
                                 '--edit-mask', self.root / 'edit.png', '--protect-mask', self.root / 'protect.png', '--method', 'flat')
        self.assertEqual(code, 0, result)
        with Image.open(output / 'corrected.png') as image:
            repaired = np.asarray(image).copy()
        immutable = np.ones(alpha.shape, dtype=bool)
        immutable[20:300, 201:400] = False
        np.testing.assert_array_equal(repaired[immutable], source_array[immutable])
        np.testing.assert_array_equal(repaired[..., 3], source_array[..., 3])
        self.assertGreater(result['measurements']['changed_pixels'], 0)
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), digest)
        repaired_bytes = (output / 'corrected.png').read_bytes()
        self.assertEqual(self.call('repair', source, '--out-dir', output)[0], 1)
        self.assertEqual((output / 'corrected.png').read_bytes(), repaired_bytes)
        self.assertEqual(self.call('repair', source, '--out-dir', self.root / 'transparent-region')[0], 2)

    def test_inspect_does_not_write_repaired_image_and_retains_full_mask(self):
        clean, alpha = fixture(*COLORS[0])
        source = self.root / 'source.png'
        damage(clean, alpha, *COLORS[0]).save(source)
        code, result = self.call('inspect', source, '--out-dir', self.root / 'inspection')
        self.assertEqual(code, 0, result)
        self.assertNotIn('after', result['measurements'])
        self.assertFalse((self.root / 'inspection/corrected.png').exists())
        with Image.open(self.root / 'inspection/candidates.png') as image:
            self.assertEqual(image.size, clean.size)
        self.assertEqual(result['omitted_items'], 0)

    def test_nonuniform_surface_is_not_mistaken_for_a_clean_result(self):
        clean, _ = fixture(*COLORS[0])
        a = np.asarray(clean).copy()
        a[:, 250:] = np.maximum(a[:, 250:].astype(int) - 30, 0)
        source = self.root / 'varied.png'
        Image.fromarray(a).save(source)
        code, result = self.call('repair', source, '--out-dir', self.root / 'no-output')
        self.assertEqual(code, 2, result)
        self.assertEqual(result['status'], 'not_applicable')
        self.assertFalse((self.root / 'no-output').exists())

    def test_long_unicode_paths_recover_complete_report_without_truncation(self):
        folder = self.root / ('讀' * 65) / ('料' * 65) / ('檔' * 65)
        folder.mkdir(parents=True)
        source = folder / ('函' * 80 + '.png')
        clean, _ = fixture(*COLORS[0])
        clean.save(source)
        output = folder / ('報' * 65)
        code, summary = self.call('inspect', source, '--out-dir', output)
        self.assertEqual(code, 0, summary)
        self.assertTrue(summary['details_omitted'])
        self.assertEqual(summary['output_dir'], str(output.resolve()))
        report = json.loads((output / summary['report']).read_text())
        self.assertEqual(report['source'], str(source.resolve()))
        self.assertEqual(report['output_dir'], str(output.resolve()))
        self.assertEqual(report['measurements']['candidate_pixels'], 0)

    def test_distinct_ink_colors_are_not_collapsed_to_one_model(self):
        clean, alpha = fixture((245, 245, 245), (20, 20, 20))
        a = np.asarray(clean).copy()
        colored = np.rint(245 + alpha[..., None] * (np.array([190, 0, 40]) - 245)).astype(np.uint8)
        a[:, 240:] = colored[:, 240:]
        with self.assertRaises(HELPER.NotApplicable):
            HELPER.process(Image.fromarray(a), (0, 0, *clean.size))

    def test_large_input_limits_failures_and_bounded_summary(self):
        clean, _ = fixture(*COLORS[0])
        source = self.root / 'large.png'
        clean.resize((1600, 1200), Image.Resampling.BOX).save(source)
        code, result = self.call('inspect', source, '--out-dir', self.root / 'large-inspection')
        self.assertEqual(code, 0, result)
        with Image.open(self.root / 'large-inspection/candidates.png') as image:
            self.assertEqual(image.size, (1600, 1200))
        cases = [('inspect', source, '--out-dir', self.root / 'bad-roi', '--roi', -1, 0, 100, 100),
                 ('repair', self.root / 'missing.png', '--out-dir', self.root / 'missing-output'),
                 ('inspect', source, '--out-dir', self.root / 'bad-args', '--threshold', 'nan')]
        for args in cases:
            with self.subTest(args=args):
                self.assertEqual(self.call(*args)[0], 1)
        huge = self.root / 'too-large-region.png'
        Image.new('RGB', (2049, 2048), 'white').save(huge)
        self.assertEqual(self.call('inspect', huge, '--out-dir', self.root / 'too-large-output')[0], 1)
        invalid = self.root / 'invalid.png'
        invalid.write_text('not an image')
        self.assertEqual(self.call('inspect', invalid, '--out-dir', self.root / 'invalid-output')[0], 1)


if __name__ == '__main__':
    unittest.main()
