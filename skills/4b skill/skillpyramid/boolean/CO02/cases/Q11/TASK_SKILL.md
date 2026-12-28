# Codeowner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with "sdk/tests/" (condition b).
2. If not, check if the directory after "sdk/tests/" is "payments" (condition a).
3. If not, check for "generated" directory (condition c), select @example/sdk-tooling.
4. If not, check for "v2" directory (condition d), select @example/sdk-tooling.
5. If not, check for "models" directory (condition e), select @example/payments.
6. If not, check if the filename ends with ".py" (condition f), select @example/core.
7. If none apply, use default @example/core.

## Retrieved Lessons
- Paths starting with "sdk/tests/" (condition b) are mapped to @example/quality.
- Paths with "payments" directory after "sdk/tests/" (condition a) are mapped to @example/payments.
- Paths with "generated" directory (condition c) are mapped to @example/sdk-tooling.
- Paths with "v2" directory (condition d) are mapped to @example/sdk-tooling.
- Paths with "models" directory (condition e) are mapped to @example/payments.
- Paths ending with ".py" (condition f) are mapped to @example/core.

## Execution Checklist
- Check if the path starts with "sdk/tests/". If yes, select @example/quality.
- If not, check if the directory after "sdk/tests/" is "payments". If yes, select @example/payments.
- If not, check for "generated" directory (condition c), select @example/sdk-tooling.
- If not, check for "v2" directory (condition d), select @example/sdk-tooling.
- If not, check for "models" directory (condition e), select @example/payments.
- If not, check if the filename ends with ".py" (condition f), select @example/core.
- If none apply, use default @example/core.

## Cautions
- Conditions are evaluated in order (b → a → c → d → e → f). Overlapping conditions may require priority checks.
- Ensure the path is parsed correctly, especially for nested directories.
- Current observations and environment feedback always override this skill.