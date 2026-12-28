# Determine File Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/sdk-tooling`.
2. If condition b is not met, check for `generated` directories (condition c) or `v2` directories (condition d). If found, assign `@example/sdk-tooling`.
3. If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- Condition b (`sdk/tests/`) maps to `@example/sdk-tooling` when true.
- Condition c (`generated`) and condition d (`v2`) also map to `@example/sdk-tooling` if met.
- The default team is `@example/core` if no conditions are satisfied.

## Execution Checklist
- Check if the path starts with `sdk/tests/`. If yes, assign `@example/sdk-tooling`.
- If not, check if any directory component is `generated` or `v2`. If yes, assign `@example/sdk-tooling`.
- If none of the above, assign `@example/core`.

## Cautions
- Conditions are evaluated in order: a → b → c → d → e.
- Ensure the path is parsed correctly and no directory components are missed.
- The default team (`@example/core`) applies only when no conditions are met.