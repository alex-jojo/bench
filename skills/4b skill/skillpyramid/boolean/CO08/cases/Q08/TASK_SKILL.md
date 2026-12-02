# Code Owner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on repository-specific CODEOWNERS rules, prioritizing directory and file structure conditions over filename extensions.

## Possible Strategies
Evaluate the file path against a prioritized set of conditions: first check if the directory after "sdk/src/" is "payments" (condition a), then check if the path starts with "sdk/tests/" (condition b), followed by presence of "generated" (condition c), "v2" (condition d), or "models" (condition e) directories. The first matching condition determines the team, with the default being "core" if none apply.

## Retrieved Lessons
- **CO-co08-h06**: In cases where both "payments" (a) and "models" (e) are present, "models" takes precedence over "payments".
- **CO-co08-h07**: The default team "core" is used when none of the conditions are met.
- **CO-co08-h20**: The presence of a "generated" directory (c) takes precedence over other conditions.
- **CO-co08-h12**: The "payments" directory (a) takes precedence over "models" (e) when the path starts with "sdk/tests/".

## Execution Checklist
1. Split the file path into components.
2. Check if the directory after "sdk/src/" is "payments" (condition a). If true, team is "@example/payments".
3. If condition a is false, check if the path starts with "sdk/tests/" (condition b). If true, team is "@example/payments".
4. If conditions a and b are false, check for a "generated" directory (condition c). If true, team is "@example/core".
5. If condition c is false, check for a "v2" directory (condition d). If true, team is "@example/sdk-tooling".
6. If conditions c and d are false, check for a "models" directory (condition e). If true, team is "@example/quality".
7. If none of the conditions are met, default to "@example/core".

## Cautions
- Conditions may have exceptions in specific examples; always verify against the repository's documented rules.
- The presence of multiple conditions (e.g., "generated" and "models") may require prioritization based on the repository's specific rules.
- The filename extension (e.g., ".ts" vs. ".py") may influence the team selection, though this is not explicitly covered by the rules.