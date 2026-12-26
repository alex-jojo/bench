# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership label for a file path based on CODEOWNERS policy rules

## Possible Strategies
Evaluate path components against ordered conditions (a, b, and composite c/d/e) to determine team ownership:
1. Check if path matches condition a (payments directory immediately after sdk/src/ or sdk/tests/)
2. Check if path starts with sdk/tests/ (condition b)
3. Check for presence of generated, v2, or models directories at any depth (composite condition)

## Retrieved Lessons
- **payments-path-rule**: Assigns `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- **CO-co04-h03**: Maps paths starting with `sdk/tests/` to `@example/quality` (condition b)
- **CO-co04-h19**: Confirms that `sdk/tests/` paths map to `@example/sdk-tooling` in some cases, but condition b takes precedence

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If true, assign `@example/payments` immediately
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If true, assign `@example/quality` (based on CO-co04-h03)
3. **Check composite condition (c/d/e)**: Does the path contain any of `generated`, `v2`, or `models` at any depth?
   - If true, assign `@example/sdk-tooling`
4. **Default**: If none of the above conditions are met, assign `@example/core`

## Cautions
- Strictly follow evaluation order (a → b → composite)
- Default team assignment is required if no conditions match
- File extensions (e.g., `.ts`) may influence team assignment indirectly
- Conflicting mappings between skills require prioritizing condition b (sdk/tests/) for `@example/quality` as per CO-co04-h03

Current observations and environment feedback always override this skill.