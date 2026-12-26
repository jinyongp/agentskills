---
name: animate-native
description: Implement or adjust React Native and Expo motion, gestures, transitions, and haptics.
license: MIT
metadata:
  author: jinyongp
  category: frontend
---

# Animate Native

Use the existing animation system, navigation primitives, and motion tokens.
Add a dependency only for an unmet requirement and check build compatibility.

Keep targets, names, focus, and alternate controls usable throughout. Preserve
feedback without haptics. Honor reduced motion and live changes where supported.
Retarget from the current position and relevant velocity. Cancel subscriptions
and obsolete completions so interruption or teardown cannot undo newer state.

For gestures and sheets, resolve ownership with nested scrolling and system
navigation. Check release, cancellation, accessible dismissal, and back behavior.
For keyboard motion, check actual field and action visibility before adding
compensation. Use the relevant [runtime guidance](references/runtime.md) for
driver, worklet, gesture, navigation, keyboard, or haptic decisions.

Exercise the changed interaction on its target platforms, including web when
affected. Report untested platforms. Verify smoothness on a representative
release build and haptic feedback on a physical device before claiming either.

Save records only when requested or needed. Use the specified path or
`<project-root>/.agents/artifacts/<run-id>/<skill-name>/` (UTC timestamp plus
unique suffix or a supplied ID). Never overwrite, commit, or publish records unasked.
