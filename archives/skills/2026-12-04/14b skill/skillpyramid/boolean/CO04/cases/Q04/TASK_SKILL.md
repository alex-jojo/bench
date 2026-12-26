# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership label for a file path based on the CODEOWNERS policy using condition evaluation rules.

## Possible Strategies
Evaluate the file path against three ordered conditions (a → b → c/d/e/f) and assign the first matching team label. If no conditions match, use the default.

## Retrieved Lessons
- **payments-path-rule**: Condition a (path starts with `sdk/src/payments/` or `sdk/tests/payments/`) maps to `@example/payments`.
- **CO-co04-h19**: Paths starting with `sdk/tests/` (condition b) map to `@example/sdk-tooling` when no deeper conditions override.
- **CO-co04-h17**: If a file has a `.py` extension (fact f) and contains `generated`, `v2`, or `models` directories (facts c/d/e), it maps to `@example/sdk-tooling`.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If **true**, assign `@example/payments`.
2. **Check Condition b**: Does the path start with `sdk/tests/`?  
   - If **true**, assign `@example/sdk-tooling` (based on CO-co04-h19).
3. **Check Condition c/d/e and f**: Does the path contain `generated`, `v2`, or `models` at any depth **and** end with `.py`?  
   - If **true**, assign `@example/sdk-tooling` (from CO-co04-h17).
4. **Default**: If none of the above, assign `@example/core`.

## Cautions
- Condition **b** (paths starting with `sdk/tests/`) may conflict with other mappings (e.g., CO-co04-h03 suggests `@example/quality`), but the most consistent evidence (CO-co04-h19) maps it to `@example/sdk-tooling`.
- If the path contains `generated`, `v2`, or `models` **and** ends with `.py`, prioritize condition c/d/e/f over condition b.
- Avoid assuming labels like `@example/quality` for paths with `sdk/tests/` unless explicitly confirmed by feedback.

Current observations and environment feedback always override this skill.