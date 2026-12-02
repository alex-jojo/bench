# Codeowners Team Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files based on path patterns using priority conditions and default rules.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b) - maps to `@example/quality`
2. If not, check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a) - maps to `@example/payments`
3. If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e) - maps to `@example/sdk-tooling` or `@example/core`
4. If none match, use default team `@example/sdk-tooling`

## Retrieved Lessons
- Paths starting with `sdk/tests/` always map to `@example/quality` (CO-co11-h10, CO-co11-h05)
- Condition b (tests) takes precedence over other conditions (CO-co11-h16, CO-co11-h13)
- Payments directory (condition a) maps to `@example/payments` (CO-co11-h08)
- Default team is `@example/sdk-tooling` when no conditions match (CO-co11-h19)

## Execution Checklist
- Check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- If not, check if directory after `sdk/src/` or `sdk/tests/` is `payments` → if yes, select `@example/payments`
- If not, check for `generated`, `v2`, or `models` directories → if found, select `@example/sdk-tooling` or `@example/core`
- If none match, select default team `@example/sdk-tooling`

## Cautions
- Always prioritize condition b (tests) over other conditions
- Verify that `generated`, `v2`, or `models` directories are evaluated only when higher-priority conditions are not met
- The presence of `v1` in the path does not inherently assign a team

Current observations and environment feedback always override this skill.