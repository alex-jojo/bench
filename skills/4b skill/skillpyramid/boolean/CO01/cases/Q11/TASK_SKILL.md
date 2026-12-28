# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path by applying the specified path interpretation rules and conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, determine the team based on deeper directory structure.
2. If the path contains a `generated` directory (condition c), assign `@example/sdk-tooling`.
3. If the path contains a `v2` directory (condition d), assign `@example/core`.
4. If the path contains a `models` directory (condition e), assign `@example/core`.
5. If the filename ends with `.py` (condition f), assign `@example/core`.
6. If none of the above conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co01-h20**: When the path starts with `sdk/tests/`, the team is determined by deeper directory structure. For example, `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` is assigned to `@example/quality`.
- **CO-co01-h04**: If the path contains a `generated` directory, the team is `@example/sdk-tooling`.
- **CO-co01-h19**: Conditions are checked in order: a, b, c, d, e, f. The first true condition determines the team.

## Execution Checklist
- Check if the path starts with `sdk/tests/`:
  - Yes → Determine team based on deeper directory structure.
  - No → Check for `generated` directory (condition c).
- If `generated` directory is present:
  - Assign `@example/sdk-tooling`.
- If not, check for `v2` directory (condition d):
  - Yes → Assign `@example/core`.
- If not, check for `models` directory (condition e):
  - Yes → Assign `@example/core`.
- If not, check if filename ends with `.py` (condition f):
  - Yes → Assign `@example/core`.
- If none of the above, default to `@example/core`.

## Cautions
- Conditions must be checked in order: a, b, c, d, e, f.
- The default team (`@example/core`) applies only if none of the conditions are met.
- Ensure the path is analyzed correctly for directory components and filename endings.
- The team assignment for paths starting with `sdk/tests/` depends on deeper directory structure and may vary based on additional factors.