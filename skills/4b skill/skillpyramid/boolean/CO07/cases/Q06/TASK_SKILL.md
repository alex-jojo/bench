# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path based on directory structure and predefined conditions.

## Possible Strategies
Evaluate the file path against the conditions in order: a (payments directory), b (sdk/tests/), c (generated), d (v2), e (models), and default. Use the first true condition to determine the team.

## Retrieved Lessons
- **path-team-determination**: Evaluates conditions in order and assigns the team based on the first true condition.
- **CO-co07-h14**: Uses the first true condition in the evaluation order to assign the correct team label.
- **CO-co07-h16**: Delegates to the path-team-determination skill for consistent team determination.

## Execution Checklist
1. Split the path into components: `sdk/src/orders/v1/custom/models/dispatch.py`.
2. Check if the directory immediately after `sdk/src/` is `payments` → `orders` → false.
3. Check if the path starts with `sdk/tests/` → `sdk/src/` → false.
4. Check if any directory component is `generated` → `orders`, `v1`, `custom`, `models` → false.
5. Check if any directory component is `v2` → `v1` → false.
6. Check if any directory component is `models` → `models` → true. Assign team `@example/core`.

## Cautions
- Conditions must be evaluated in order (a → b → c → d → e → default).
- The default team (`@example/core`) is only used when none of the conditions are met.
- File extensions (e.g., `.py`) do not influence team determination.
- Current observations and environment feedback always override this skill.