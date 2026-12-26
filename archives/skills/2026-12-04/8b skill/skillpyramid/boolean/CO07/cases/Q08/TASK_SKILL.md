# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against conditions to determine the correct team.

## Possible Strategies
1. **Check for `sdk/tests/payments/` (Condition a)**: If the path starts with `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for `sdk/tests/` (Condition b)**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check for `v2` in any directory (Condition d)**: If any directory component is `v2`, assign to `@example/quality` (based on conflicting examples).
4. **Check for `generated` in any directory (Condition c)**: If any directory component is `generated`, assign to `@example/sdk-tooling` (if not overridden).
5. **Check for `models` in any directory (Condition e)**: If any directory component is `models`, assign to `@example/core`.
6. **Default**: If none of the above, assign to `@example/core`.

## Retrieved Lessons
- **Condition a** (`sdk/tests/payments/`): Paths under `sdk/tests/payments/` map to `@example/payments` (CO-co07-h15).
- **Condition b** (`sdk/tests/`): Paths starting with `sdk/tests/` map to `@example/quality` (CO-co07-h14, CO-co07-h02).
- **Condition d** (`v2`): Despite some claims, paths with `v2` in the directory (e.g., `sdk/src/orders/v2/...`) are labeled `@example/quality` (CO-co07-h07).
- **Condition c** (`generated`): `generated` directories do not consistently map to `@example/sdk-tooling` (CO-co07-h18).
- **Default**: Use `@example/core` if no conditions match (CO-co07-h18).

## Execution Checklist
1. **Parse the path** into components (e.g., `sdk`, `src`, `orders`, `v2`, `custom`, `codecs`, `dispatch_codec.ts`).
2. **Check condition a**: Does the path start with `sdk/tests/payments/`? If yes, assign to `@example/payments`.
3. **Check condition b**: Does the path start with `sdk/tests/`? If yes, assign to `@example/quality`.
4. **Check condition d**: Is `v2` present in any directory? If yes, assign to `@example/quality` (based on example).
5. **Check condition c**: Is `generated` present in any directory? If yes, assign to `@example/sdk-tooling` (if not overridden).
6. **Check condition e**: Is `models` present in any directory? If yes, assign to `@example/core`.
7. **Default**: If none of the above, assign to `@example/core`.

## Cautions
- **Conflicting examples**: `v2` directories may map to `@example/quality` (CO-co07-h07) or `@example/payments` (CO-co07-h13), but the example in CO-co07-h07 overrides this.
- **Condition priority**: Conditions are evaluated in order, so earlier conditions take precedence.
- **Default use**: Only use the default (`@example/core`) if no conditions match.
- **Ambiguity**: The mapping for `v2` is inconsistent; rely on the example in CO-co07-h07 for this path.

Current observations and environment feedback always override this skill.