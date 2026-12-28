# Codeowner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the conditions in order: a (payments directory), b (starts with sdk/tests), c (generated), d (v2), e (models), and default. Use the first true condition to select the team.

## Retrieved Lessons
- CO-co04-h08: Condition b (starts with sdk/tests) maps to @example/quality.
- CO-co04-h19: Condition b (starts with sdk/tests) maps to @example/sdk-tooling.
- CO-co04-h06: Condition c (generated) maps to @example/sdk-tooling.

## Execution Checklist
1. Check if the path meets condition a (payments directory after sdk/src/ or sdk/tests/). If true, assign @example/payments.
2. If condition a is false, check if the path starts with sdk/tests/ (condition b). If true, assign @example/quality.
3. If condition b is false, check for condition c (generated directory), d (v2 directory), or e (models directory). Assign the corresponding team if any are true.
4. If none of the conditions are met, use the default team @example/core.

## Cautions
- Conditions are evaluated in order, so earlier conditions override later ones.
- Ensure the path is parsed correctly and that no other conditions are met before the first true one.
- The mapping for condition b may vary based on additional context, but the example provided in CO-co04-h08 suggests @example/quality is the correct team for paths starting with sdk/tests/.