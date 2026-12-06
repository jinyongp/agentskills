# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2,<3", "pillow>=11,<13", "scipy>=1.14,<2"]
# ///
"""Inspect or conservatively reduce halos on a locally flat, single-ink surface.

This is a two-color image model, not a semantic defect classifier. No image API.
"""

import argparse
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageOps, UnidentifiedImageError
from scipy.ndimage import distance_transform_edt

MAX_IMAGE_PIXELS = 16_777_216
MAX_REGION_PIXELS = 4_194_304
MAX_OUTPUT_CHARS = 4000


class NotApplicable(ValueError):
    pass


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError('Invalid arguments; run --help for usage.')


def color(value):
    if len(value) != 7 or value[0] != '#':
        raise ValueError('Colors must use #RRGGBB.')
    try:
        return np.array([int(value[i:i + 2], 16) for i in (1, 3, 5)], dtype=float)
    except ValueError:
        raise ValueError('Colors must use #RRGGBB.') from None


def read_image(path):
    with Image.open(path) as source:
        if source.width * source.height > MAX_IMAGE_PIXELS:
            raise ValueError('Image exceeds 16,777,216 pixels; supply a smaller source.')
        if getattr(source, 'n_frames', 1) != 1 or source.mode not in ('RGB', 'RGBA'):
            raise ValueError('Use a single-frame, 8-bit RGB or RGBA image.')
        im = ImageOps.exif_transpose(source)
        im.load()
        return im.copy(), source.info.get('icc_profile')


def region_box(size, roi):
    width, height = size
    x, y, w, h = roi if roi else (0, 0, width, height)
    if min(x, y) < 0 or min(w, h) < 1 or x + w > width or y + h > height:
        raise ValueError('ROI must be x y width height inside the displayed image.')
    if w * h > MAX_REGION_PIXELS:
        raise ValueError('ROI exceeds 4,194,304 pixels; select a smaller region.')
    return x, y, x + w, y + h


def read_mask(path, size, box, default):
    if path is None:
        return np.full((box[3] - box[1], box[2] - box[0]), default, dtype=bool)
    with Image.open(path) as mask:
        if mask.size != size or getattr(mask, 'n_frames', 1) != 1:
            raise ValueError('Masks must be single-frame and match the displayed image dimensions.')
        return np.asarray(mask.convert('L').crop(box)) > 127


def mix_projection(pixels, background, ink):
    """Accept both encoded-sRGB and linear-light antialiasing color mixtures."""
    def linear(v):
        v = v / 255
        return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)

    def encoded(v):
        return 255 * np.where(v <= 0.0031308, 12.92 * v, 1.055 * np.maximum(v, 0) ** (1 / 2.4) - 0.055)

    direction = ink - background
    alpha = np.clip(np.sum((pixels - background) * direction, axis=-1) / np.dot(direction, direction), 0, 1)
    projection = background + alpha[..., None] * direction
    error = np.mean((pixels - projection) ** 2, axis=-1)
    b, f, p = linear(background), linear(ink), linear(pixels)
    direction = f - b
    other_alpha = np.clip(np.sum((p - b) * direction, axis=-1) / np.dot(direction, direction), 0, 1)
    other = encoded(b + other_alpha[..., None] * direction)
    other_error = np.mean((pixels - other) ** 2, axis=-1)
    choose = other_error < error
    return np.where(choose[..., None], other, projection), np.sqrt(np.minimum(error, other_error)), np.where(choose, other_alpha, alpha)


def fit(pixels, background=None, ink=None, radius=12, method='projection'):
    if background is None:
        quantized = pixels.astype(np.uint16) // 8
        keys = quantized[..., 0] * 1024 + quantized[..., 1] * 32 + quantized[..., 2]
        common = np.bincount(keys.ravel(), minlength=32768).argmax()
        background = np.median(pixels[keys == common], axis=0)
    separation = np.linalg.norm(pixels - background, axis=-1)
    if ink is None:
        ink = np.median(pixels[separation >= np.percentile(separation, 99)], axis=0)
    contrast = np.linalg.norm(ink - background)
    if contrast < 40:
        raise NotApplicable('No sufficiently contrasting foreground; supply actual colors or another region.')
    core = separation >= contrast * 0.5
    if not 0.002 <= np.mean(core) <= 0.45:
        raise NotApplicable('Foreground coverage does not fit sparse lettering on a flat surface.')
    distance = distance_transform_edt(~core)
    far = distance >= radius + 2
    if np.count_nonzero(far) < max(128, pixels.shape[0] * pixels.shape[1] * 0.01):
        raise NotApplicable('Too little distant background; include more blank surface or reduce radius.')
    # Refine the observed background without using contaminated edge pixels.
    observed = np.median(pixels[far], axis=0)
    spread = np.linalg.norm(pixels[far] - observed, axis=-1) / np.sqrt(3)
    # Flat restoration explicitly assumes the variation is unwanted. Permit the
    # weak blotches it is meant to remove, while keeping projection's tight gate.
    spread_limit = max(6, contrast / np.sqrt(3) * 0.08) if method == 'flat' else 6
    if np.percentile(spread, 90) > spread_limit:
        raise NotApplicable('Background is not locally uniform; narrow ROI or use a texture-aware repair tool.')
    if np.linalg.norm(observed - background) > 10:
        raise NotApplicable('Requested background does not match distant pixels; use observed colors.')
    background = observed
    _, foreground_error, _ = mix_projection(pixels[core], background, ink)
    # Scale tolerance with contrast: high-contrast colored strokes can vary more
    # in absolute RGB while their weak-coverage background mixture barely changes.
    if np.percentile(foreground_error, 90) > contrast / np.sqrt(3) * 0.08:
        raise NotApplicable('Foreground does not fit one ink color; isolate a single-color region.')
    return background, ink, core, distance, far


def stats(error, near, far, first_ring, threshold):
    def summary(mask):
        values = error[mask]
        return {'pixels': int(values.size), 'deviation_p90': round(float(np.percentile(values, 90)), 3) if values.size else 0,
                'above_threshold_pct': round(float(np.mean(values > threshold) * 100), 3) if values.size else 0}
    return {'near': summary(near), 'first_pixel_ring': summary(first_ring), 'distant_background': summary(far)}


def process(im, box, background=None, ink=None, edit=None, protect=None, threshold=4, radius=12, strength=1, method='projection'):
    original = np.asarray(im.crop(box)).copy()
    if original.shape[-1] == 4 and np.any(original[..., 3] != 255):
        raise NotApplicable('Selected region contains transparency; choose an opaque surface.')
    pixels = original[..., :3].astype(float)
    b, f, core, distance, far = fit(pixels, background, ink, radius, method)
    projection, error, alpha = mix_projection(pixels, b, f)
    near = (distance > 0) & (distance <= radius)
    first_ring = (distance > 0) & (distance <= 1)
    allowed = np.ones(core.shape, dtype=bool) if edit is None else edit
    protected = np.zeros(core.shape, dtype=bool) if protect is None else protect
    ink_support = core | (alpha >= 0.12)
    support_distance = distance_transform_edt(~ink_support)
    background_region = support_distance > 1.5
    candidates = near & ~ink_support & (error > threshold)
    target = projection.copy()
    if method == 'flat':
        # An explicit flat-surface assumption resolves the ink-like-background
        # ambiguity spatially. Keep rounding-sized changes and edge antialiasing.
        background_error = np.linalg.norm(pixels - b, axis=-1) / np.sqrt(3)
        candidates |= background_region & (background_error > 1)
        target[background_region] = b
    elif method != 'projection':
        raise ValueError('Unknown repair method.')
    candidates &= allowed & ~protected & ~ink_support
    repaired = original.copy()
    target = np.rint(np.clip(pixels + strength * (target - pixels), 0, 255)).astype(np.uint8)
    repaired[..., :3][candidates] = target[candidates]
    _, after_error, _ = mix_projection(repaired[..., :3].astype(float), b, f)
    changed = np.any(repaired != original, axis=-1)

    def measure(departure, values):
        result = stats(departure, near, far, first_ring, threshold)
        background_values = np.linalg.norm(values[background_region] - b, axis=-1) / np.sqrt(3)
        result['background_spread'] = {'pixels': int(background_values.size),
                                       'deviation_p90': round(float(np.percentile(background_values, 90)), 3) if background_values.size else 0,
                                       'rms': round(float(np.sqrt(np.mean(background_values ** 2))), 3) if background_values.size else 0}
        return result

    report = {'background_rgb': b.astype(int).tolist(), 'ink_rgb': np.rint(f).astype(int).tolist(),
              'candidate_pixels': int(candidates.sum()), 'changed_pixels': int(changed.sum()),
              'protected_pixels': int((protected | ink_support).sum()),
              'protected_changed_pixels': int(np.count_nonzero(changed & (protected | ink_support))),
              'before': measure(error, pixels), 'after': measure(after_error, repaired[..., :3].astype(float))}
    return repaired, candidates, report


def main(argv=None):
    parser = Parser(description=__doc__)
    parser.add_argument('mode', choices=['inspect', 'repair'])
    parser.add_argument('input', type=Path)
    parser.add_argument('--out-dir', type=Path, required=True, help='New directory; existing paths are never replaced.')
    parser.add_argument('--roi', type=int, nargs=4, metavar=('X', 'Y', 'WIDTH', 'HEIGHT'))
    parser.add_argument('--background', type=color)
    parser.add_argument('--ink', type=color)
    parser.add_argument('--edit-mask', type=Path, help='White allows edits; black excludes them. Does not alter color fitting.')
    parser.add_argument('--protect-mask', type=Path, help='White protects pixels; black adds no protection.')
    parser.add_argument('--threshold', type=float, default=4, help='RGB RMS departure; heuristic, not a perceptual score.')
    parser.add_argument('--radius', type=int, default=12, help='Maximum distance from foreground in source pixels.')
    parser.add_argument('--strength', type=float, default=1)
    parser.add_argument('--method', choices=['projection', 'flat'], default='projection', help='flat restores an intentionally uniform background; can remove faint isolated marks.')
    output_dir = None
    try:
        args = parser.parse_args(argv)
        if not 0 < args.threshold <= 255 or not 2 <= args.radius <= 32 or not 0 < args.strength <= 1:
            raise ValueError('Use threshold in (0,255], radius in [2,32], strength in (0,1].')
        paths = [p for p in (args.input, args.out_dir, args.edit_mask, args.protect_mask) if p is not None]
        if any(len(str(p.resolve())) > 500 for p in paths):
            raise ValueError('A path exceeds 500 characters; use a shorter exact path.')
        if args.out_dir.exists() or args.out_dir.is_symlink():
            raise ValueError('Output directory already exists; choose a new directory.')
        im, icc = read_image(args.input)
        box = region_box(im.size, args.roi)
        edit = read_mask(args.edit_mask, im.size, box, True)
        protect = read_mask(args.protect_mask, im.size, box, False)
        repaired, candidates, measurements = process(im, box, args.background, args.ink, edit, protect, args.threshold, args.radius, args.strength, args.method)
        if args.mode == 'inspect':
            measurements.pop('after')
            measurements.pop('changed_pixels')
        result = {'status': 'candidates' if measurements['candidate_pixels'] else 'no_candidates', 'mode': args.mode,
                  'source': str(args.input.resolve()), 'output_dir': str(args.out_dir.resolve()),
                  'roi_xywh': [box[0], box[1], box[2] - box[0], box[3] - box[1]],
                  'heuristic_only': True, 'method': args.method, 'threshold': args.threshold, 'radius': args.radius, 'strength': args.strength,
                  'icc_profile_present': bool(icc), 'measurements': measurements,
                  'limitations': ['Flat opaque surface and one ink color only.',
                                 'Flat mode can remove faint isolated details; use only for an intentionally uniform surface.' if args.method == 'flat' else 'Along-mixture blotches can remain; inspect visually.',
                                 'Lower deviation is not proof of better appearance.'],
                  'omitted_items': 0, 'artifacts': ['report.json', 'candidates.png']}
        args.out_dir.mkdir(parents=True, exist_ok=False)
        output_dir = args.out_dir
        mask = Image.new('L', im.size)
        mask.paste(Image.fromarray(candidates.astype(np.uint8) * 255), box[:2])
        mask.save(output_dir / 'candidates.png')
        if args.mode == 'repair':
            corrected = im.copy()
            corrected.paste(Image.fromarray(repaired), box[:2])
            corrected.save(output_dir / 'corrected.png', icc_profile=icc)
            comparison = Image.new('RGB', ((box[2] - box[0]) * 2, box[3] - box[1]))
            comparison.paste(im.crop(box).convert('RGB'), (0, 0))
            comparison.paste(Image.fromarray(repaired).convert('RGB'), (box[2] - box[0], 0))
            comparison.save(output_dir / 'comparison.png')
            result['artifacts'].extend(['corrected.png', 'comparison.png'])
        (output_dir / 'report.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
        message = json.dumps(result, ensure_ascii=True)
        if len(message) + 1 > MAX_OUTPUT_CHARS:
            message = json.dumps({'status': result['status'], 'output_dir': result['output_dir'], 'details_omitted': True,
                                  'report': 'report.json', 'reason': 'Read the complete report for measurements and exact paths.'})
        print(message)
        return 0
    except NotApplicable as exc:
        print(json.dumps({'status': 'not_applicable', 'reason': str(exc), 'writes': False, 'omitted_items': 0}))
        return 2
    except (OSError, ValueError, UnidentifiedImageError, Image.DecompressionBombError) as exc:
        reason = str(exc) if isinstance(exc, ValueError) else 'Unable to read input or write output; check file format, paths, and permissions.'
        print(json.dumps({'status': 'error', 'reason': reason, 'error_type': type(exc).__name__,
                          'partial_output_dir': str(output_dir.resolve()) if output_dir else None, 'omitted_items': 0}))
        return 1


if __name__ == '__main__':
    sys.exit(main())
