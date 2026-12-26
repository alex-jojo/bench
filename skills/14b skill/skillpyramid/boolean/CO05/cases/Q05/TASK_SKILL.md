# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on hierarchical directory structure and file extensions.

## Possible Strategies
Evaluate path components in strict priority order: 
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`
2. Check for presence of `generated`, `v2`, or `models` directories at any depth
3. Check if file ends with `.py`
4. Default to `@example/core` if none match

## Retrieved Lessons
- **CO-co05-h18**: Hierarchical path evaluation prioritizes `payments` directories over `generated`/`v2`/`models` directories.
- **CO-co05-h04**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are assigned to `@example/payments` regardless of deeper directories.
- **CO-co05-h17**: Payment-specific paths override nested `generated`/`models` directories in evaluation.

## Execution Checklist
1. **Check Payments Directory**: Confirm path starts with `sdk/src/payments/` or `sdk/tests/payments/` (highest priority).
2. **Check Generated/Tooling Directories**: If payments condition fails, check if any directory component is `generated`, `v2`, or `models` (at any depth).
3. **Check Python File**: If neither condition matches, check if filename ends with `.py` (not applicable here).
4. **Default Assignment**: If all conditions fail, assign to `@example/core`.

## Cautions
- Strictly follow evaluation order: payments > generated/v2/models > .py > default.
- Avoid assuming file purpose overrides directory structure.
- TypeScript files (`.ts`) are not covered by `.py` condition but still fall under the default unless another condition matches.

Current observations and environment feedback always override this skill.