# Determine File Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the defined conditions in order. The first matching condition determines the team. If none match, use the default.

## Retrieved Lessons
- **Condition b (sdk/tests/)**: Path starting with `sdk/tests/` maps to `@example/sdk-tooling` (CO-co04-h19).
- **Condition d (v2 directory)**: If `v2` is present in the path, team is `@example/core` (CO-co04-h18).
- **Condition a (payments directory)**: If the directory after `sdk/tests/` is `payments`, team is `@example/payments` (CO-co04-h10).
- **Condition c (generated directory)**: If `generated` is present, team is `@example/sdk-tooling` (CO-co04-h06).
- **Condition e (models directory)**: If `models` is present, team is `@example/core` (CO-co04-h18).

## Execution Checklist
1. **Check condition b**: Does the path start with `sdk/tests/`?  
   - **Yes**: Assign team `@example/sdk-tooling`.  
   - **No**: Proceed to next condition.

2. **Check condition c**: Does the path contain a `generated` directory?  
   - **Yes**: Assign team `@example/sdk-tooling`.  
   - **No**: Proceed to next condition.

3. **Check condition d**: Does the path contain a `v2` directory?  
   - **Yes**: Assign team `@example/core`.  
   - **No**: Proceed to next condition.

4. **Check condition e**: Does the path contain a `models` directory?  
   - **Yes**: Assign team `@example/core`.  
   - **No**: Proceed to next condition.

5. **Check condition f**: Does the filename end with `.py`?  
   - **Yes**: Assign team `@example/core`.  
   - **No**: Use default team `@example/core`.

## Cautions
- Conditions are evaluated in strict order. Ensure the path is parsed correctly and that no conflicting conditions are overlooked.
- The presence of multiple conditions (e.g., `v2` and `models`) does not override condition b if it is true.
- The default team (`@example/core`) applies only when none of the conditions are met.
- Always prioritize condition b over other conditions if it is true.