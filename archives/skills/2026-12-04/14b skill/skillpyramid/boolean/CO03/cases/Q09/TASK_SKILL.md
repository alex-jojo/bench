# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on predefined path evaluation rules.

## Possible Strategies
1. **Ordered Path Evaluation**: Apply conditions a (immediate `payments` directory), b (starts with `sdk/tests/`), and combined c/d/e (any `generated`, `v2`, or `models` directory) in sequence.
2. **Override Rule**: If the path contains `generated`, `v2`, or `models` at any depth, assign to `@example/sdk-tooling` even if earlier conditions (a or b) are met.

## Retrieved Lessons
- **CO-co03-h08**: Immediate `payments` directory after `sdk/src/` or `sdk/tests/` triggers `@example/payments` assignment.
- **CO-co03-h05**: Paths containing `generated`, `v2`, or `models` directories override earlier conditions and are assigned to `@example/sdk-tooling`.
- **ordered-path-evaluation**: Systematically evaluates conditions a → b → c/d/e in sequence, with the first true condition determining the team.

## Execution Checklist
1. **Check for Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If **yes**, proceed to **Step 2**.
   - If **no**, proceed to **Step 3**.
2. **Check for Override (generated/v2/models)**:
   - Does the path contain any directory component `generated`, `v2`, or `models` at any depth?
   - If **yes**, assign to `@example/sdk-tooling` and **skip further checks**.
   - If **no**, proceed to **Step 3**.
3. **Check for Condition b**: Does the path start with `sdk/tests/`?
   - If **yes**, assign to `@example/quality`.
   - If **no**, proceed to **Step 4**.
4. **Check for Condition c/d/e**: Does the path contain any directory component `generated`, `v2`, or `models`?
   - If **yes**, assign to `@example/sdk-tooling`.
   - If **no**, proceed to **Step 5**.
5. **Default**: Assign to `@example/core`.

## Cautions
- **Override Priority**: The presence of `generated`, `v2`, or `models` directories **overrides** conditions a and b.
- **Strict Evaluation Order**: Conditions are evaluated in the order a → b → c/d/e, but overrides may bypass this sequence.
- **No Overriding of Condition a**: If the path meets condition a and **does not** contain `generated`, `v2`, or `models`, it is assigned to `@example/payments` regardless of other factors.

Current observations and environment feedback always override this skill.