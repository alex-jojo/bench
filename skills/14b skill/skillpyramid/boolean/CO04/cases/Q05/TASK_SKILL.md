# File Ownership Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path in a code repository using CODEOWNERS policy rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership, prioritizing earlier conditions. Use retrieved lessons to resolve conflicts between rules.

## Retrieved Lessons
- **CO-co04-h19** establishes that if a path starts with `sdk/tests/` (condition b) **and** ends with `.py` (condition f), it maps to `@example/sdk-tooling`.
- **CO-co04-h09** confirms that paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) map to `@example/payments`.
- **CO-co04-h03** indicates that paths starting with `sdk/tests/` (condition b) may map to `@example/quality`, but this conflicts with CO-co04-h19's rule.
- **CO-co04-h17** clarifies that if conditions a and b are false, and the path contains `generated`, `v2`, `models`, or ends with `.py` (conditions c/d/e/f), it maps to `@example/sdk-tooling`.
- **CO-co04-h02** states that if no conditions apply, the default is `@example/core`.

## Execution Checklist
1. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?
   - If true → `@example/payments`
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If true and filename ends with `.py` (condition f) → `@example/sdk-tooling`
   - If true but no `.py` extension → `@example/quality` (per CO-co04-h03)
3. **Check condition c/d/e/f**: Does the path contain `generated`, `v2`, `models` (any depth) or end with `.py`?
   - If true → `@example/sdk-tooling` (per CO-co04-h17)
4. **Default**: If none of the above apply → `@example/core`

## Cautions
- Prioritize condition a (payments module) first, as it takes precedence over other conditions.
- Conflicts between CO-co04-h03 (b → @example/quality) and CO-co04-h19 (b AND f → @example/sdk-tooling) are resolved by evaluating the presence of `.py` in condition b.
- The presence of `generated`, `v2`, or `models` in the path (conditions c/d/e) does not override condition a if it is true.
- Always follow the order of condition evaluation: a → b → c/d/e/f → default.

Current observations and environment feedback always override this skill.