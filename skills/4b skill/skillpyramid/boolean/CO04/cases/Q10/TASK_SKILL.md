# Determine Team by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Analyze the file path to determine the owning team based on directory structure and filename rules.

## Possible Strategies
1. Split the path into components and check conditions in order (a, b, c, d, e, f).
2. Apply the first satisfied condition's team. If none, use the default.
3. Prioritize conditions as defined in the task rules.

## Retrieved Lessons
- **Condition b** (path starts with `sdk/tests/`) maps to `@example/sdk-tooling` (CO-co04-h19).
- **Condition c** (contains `generated`) maps to `@example/sdk-tooling` (CO-co04-h17).
- **Condition a** (payments directory after `sdk/src/`) maps to `@example/payments` (CO-co04-h11).
- **Condition d** (contains `v2`) maps to `@example/core` (CO-co04-h18).

## Execution Checklist
1. Split the path into components. The last component is the filename.
2. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/sdk-tooling`.
3. Check if any directory component is `generated` (condition c). If true, assign `@example/sdk-tooling`.
4. Check if the directory immediately after `sdk/src/` is `payments` (condition a). If true, assign `@example/payments`.
5. Check if any directory component is `v2` (condition d). If true, assign `@example/core`.
6. Check if the filename ends with `.py` (condition f). If true, assign `@example/quality`.
7. If none of the conditions are met, assign the default team `@example/core`.

## Cautions
- Conditions must be checked in the specified order (a, b, c, d, e, f).
- Verify directory components and filename endings accurately.
- The default team is `@example/core` if no conditions are satisfied.
- Ensure the path is split correctly and components are evaluated at all depths.