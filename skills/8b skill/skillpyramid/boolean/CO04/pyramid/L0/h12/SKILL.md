---
name: CO-co04-h12
description: |
  The observation establishes that paths containing `generated`, `v2`, or `models` in any directory component (condition 3) map to `@example/sdk-tooling`. The incorrect submission for H12 (`@example/quality`) suggests a misapplication of condition 2 (path starting with `sdk/tests/`), which is not the case here. This rules out `@example/quality` for paths with `generated` directories. However, the presence of `generated` alone does not definitively confirm `@example/sdk-tooling` in all cases, as other conditions (e.g., `payments` directories) could override it.
---

The observation establishes that paths containing `generated`, `v2`, or `models` in any directory component (condition 3) map to `@example/sdk-tooling`. The incorrect submission for H12 (`@example/quality`) suggests a misapplication of condition 2 (path starting with `sdk/tests/`), which is not the case here. This rules out `@example/quality` for paths with `generated` directories. However, the presence of `generated` alone does not definitively confirm `@example/sdk-tooling` in all cases, as other conditions (e.g., `payments` directories) could override it. 

**Skill**: If any directory in the path is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`. This is supported by H12, where the `generated` directory in `sdk/src/orders/v1/generated/...` correctly maps to `@example/sdk-tooling`, contradicting the incorrect `@example/quality` label. 

**Unresolved**: The example does not test whether `generated` directories in non-`sdk` paths (e.g., `third_party/generated/file.py`) might map to a different team.
