# Determine File Owner by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on repository CODEOWNERS policy conditions.

## Possible Strategies
Evaluate the file path against conditions in order: 
1. Check if the directory after `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for `generated` (condition c), `v2` (condition d), or `models` (condition e) directories at any depth
4. Check if the filename ends with `.py` (condition f)
The first true condition determines the team; otherwise, use the default.

## Retrieved Lessons
- **CO-co07-h02**: Paths starting with `sdk/tests/` map to `@example/quality` (condition b)
- **CO-co07-h14**: `sdk/tests/` paths always map to `@example/quality` regardless of other directories
- **CO-co07-h06**: `sdk/tests/` paths override other conditions (e.g., `generated`, `v2`)

## Execution Checklist
1. Split the path into components starting from `sdk/tests/`
2. Check if the immediate next directory is `payments` (condition a)
3. If not, check if the path starts with `sdk/tests/` (condition b)
4. If condition b is true, assign `@example/quality`
5. If condition b is false, check for `generated`, `v2`, or `models` directories at any depth
6. If none of the above, check if the filename ends with `.py` (condition f)
7. If all conditions fail, default to `@example/core`

## Cautions
- Conditions are evaluated in strict order: a → b → c/d/e → f
- `sdk/tests/` paths always take precedence over other conditions
- `generated` directories do not override condition b if it is already true
- Filename endings only apply if no other conditions are met

Current observations and environment feedback always override this skill.