# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify SDK file ownership by evaluating directory structure and filename patterns against predefined rules.

## Possible Strategies
1. Parse the file path into directory components
2. Check conditions in strict order: 
   - Payments directory (a) > Tests prefix (b) > Tooling directories (c/d/e) > Default (f)
3. Apply the first matching rule from the ordered conditions

## Retrieved Lessons
- Use directory structure and filename patterns to determine ownership
- Payments directory (a) takes priority over tests prefix (b)
- Tooling directories (c/d/e) are depth-agnostic
- Filename extensions (f) are only relevant if no other conditions apply

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If not, check if path starts with `sdk/tests/` (condition b)
- If not, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
- If none apply, check if filename ends with `.py` (condition f)
- Default to `@example/quality` if no conditions match

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e → f
- Paths with multiple matching directories (e.g., generated/models) require depth-agnostic checks
- Filename extensions (.py) are only relevant for condition f
- Always verify against the full path components, not just immediate parent directories

Current observations and environment feedback always override this skill.