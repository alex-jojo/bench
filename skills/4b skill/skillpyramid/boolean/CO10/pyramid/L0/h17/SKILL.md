---
name: CO-co10-h17
description: |
  Skill:
---

The correct team for the file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` is determined by the presence of the `generated` directory component (condition **c**), which maps to the team `@example/sdk-tooling`. The user's submission of `@example/quality` was incorrect because the path does not start with `sdk/tests` (condition **b**) and the `generated` directory is present, triggering condition **c**.

### Skill:
If the file path contains a directory component exactly named `generated`, assign the team `@example/sdk-tooling`. This overrides earlier conditions (e.g., `sdk/tests/` or `payments/` directories). If no such component exists, check other conditions (e.g., `sdk/tests/` for `@example/quality` or `payments/` for `@example/payments`). If none apply, default to `@example/core`.

### Instance-Specific Guidance:
- **Condition c** (`generated`) takes precedence over `sdk/tests/` (condition **b**) and `payments/` (condition **a**).
- The presence of `generated` in any directory (e.g., `orders/v1/generated/`) unambiguously assigns the team to `@example/sdk-tooling`.

### Unresolved Alternative:
If a file path contains both `generated` and `payments` directories (e.g., `sdk/src/payments/generated/...`), the `generated` component still triggers condition **c**, overriding the `payments` check. This remains consistent with the rules.
