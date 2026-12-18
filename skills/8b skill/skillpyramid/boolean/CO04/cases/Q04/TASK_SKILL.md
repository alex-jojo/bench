# Codeowners Path Team Identifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into teams based on directory and filename patterns using priority conditions.

## Possible Strategies
1. Check for `generated`, `v2`, or `models` directories at any depth (condition c/d/e)
2. Verify if the path starts with `sdk/tests/` (condition b)
3. Confirm if the path contains `payments` directory after `sdk/src/` or `sdk/tests/` (condition a)
4. Apply default rule if no conditions match (filename ends with `.py`, condition f)

## Retrieved Lessons
- Paths with `generated`, `v2`, or `models` directories always map to `@example/sdk-tooling` (CO-co04-h12, CO-co04-h04)
- `sdk/tests/` prefix maps to `@example/sdk-tooling` when unobscured by other rules (CO-co04-h19)
- `sdk/tests/payments/` structure maps to `@example/payments` (CO-co04-h09)
- Filename extensions (`.py`) only influence the default condition

## Execution Checklist
1. Split the path into components and identify all directory names
2. Check for `generated`, `v2`, or `models` at any depth:
   - If found, assign `@example/sdk-tooling`
3. If no match, check if path starts with `sdk/tests/`:
   - If yes, assign `@example/sdk-tooling`
4. If no match, check if directory after `sdk/src/` or `sdk/tests/` is `payments`:
   - If yes, assign `@example/payments`
5. If no match, check if filename ends with `.py`:
   - If yes, assign `@example/core`
6. If all checks fail, assign `@example/quality`

## Cautions
- Conditions must be evaluated in strict priority order
- `generated`, `v2`, and `models` directories always override `sdk/tests/` prefix
- Filename extensions only influence the default condition
- The presence of `payments` directory after `sdk/tests/` takes precedence over other conditions
- Avoid assuming directory structures not explicitly stated in the path

Current observations and environment feedback always override this skill.