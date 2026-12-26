# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a team label to a file path based on hierarchical conditions involving directory structure and filename patterns.

## Possible Strategies
Evaluate the file path against ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) AND the filename ends with `.py` (condition f)

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritized evaluation of path patterns, with `@example/payments` taking precedence
- **ordered-path-team-assignment**: Condition-based team assignment logic with strict evaluation order (a > b > c/d/e+f)
- **CO-co03-h19**: Files in `generated` directories are explicitly managed by `@example/sdk-tooling`
- **CO-co03-h07**: Paths containing `v2` or `models` with `.py` files are assigned to `@example/quality` in some cases
- **CO-co03-h18**: Presence of `models` directory overrides other conditions and maps to `@example/core`

## Execution Checklist
1. Split the path on `/` and identify the filename (`dispatch_codec.py`)
2. Check if condition a is true:
   - Directory after `sdk/src/` is `orders` → **False**
3. Check if condition b is true:
   - Path starts with `sdk/src/` → **False**
4. Check for conditions c/d/e and f:
   - Directory component `v2` is present (condition d) → **True**
   - Filename ends with `.py` (condition f) → **True**
   - Combined (d AND f) → **True**
5. Assign `@example/sdk-tooling` based on conditions c/d/e+f

## Cautions
- Condition ordering is critical: `@example/payments` takes precedence over all other conditions
- `generated`, `v2`, and `models` only influence assignments when combined with `.py` files
- Default to `@example/core` only when no other conditions are met
- `models` directory has conflicting rules in some retrieved skills; prioritize explicit `.py` file checks

Current observations and environment feedback always override this skill.