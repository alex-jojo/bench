# File-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path using ordered conditions and CODEOWNERS rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e/f) to assign to one of four teams. Prioritize condition a (payments directory), then condition b (sdk/tests/ prefix), then condition c/d/e/f (generated, v2, models, or .py).

## Retrieved Lessons
- **payments-path-rule**: Assigns `@example/payments` if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
- **CO-co04-h19**: Confirms that paths starting with `sdk/tests/` map to `@example/sdk-tooling` (e.g., `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` → `@example/sdk-tooling`).
- **CO-co04-h18**: Notes that paths with `v2` or `models` directories map to `@example/sdk-tooling` unless higher-priority conditions (like a or b) are met.
- **CO-co04-h02**: States that if none of the conditions are met, the default is `@example/core`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? If yes, assign `@example/payments`.
2. **Check condition b**: Does the path start with `sdk/tests/`? If yes, assign `@example/sdk-tooling` (based on CO-co04-h19).
3. **Check condition c/d/e/f**: Does the path contain `generated`, `v2`, or `models` at any depth, and does the filename end with `.py`? If yes, assign `@example/sdk-tooling`.
4. **Default**: If none of the above, assign `@example/core`.

## Cautions
- Ensure condition order is strictly followed (a → b → c/d/e/f).
- Verify that `generated`, `v2`, or `models` checks apply to any depth in the path.
- Confirm that `.py` extension is required for condition c/d/e/f.
- Do not assume `@example/quality` unless explicitly stated in the rules (no direct mapping exists for this label in the provided conditions).

Current observations and environment feedback always override this skill.