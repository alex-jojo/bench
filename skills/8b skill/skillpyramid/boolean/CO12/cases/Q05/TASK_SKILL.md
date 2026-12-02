# Condition to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file based on its path structure using a prioritized evaluation of conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
2. If not, check for directories `generated`, `v2`, or `models` at any depth (conditions c/d/e) - assign to `@example/sdk-tooling`
3. If none match, default to `@example/core`

## Retrieved Lessons
- Prioritize condition a (payments directory) over condition b (tests directory)
- Treat `generated`, `v2`, and `models` directories as separate conditions with equal priority
- The filename suffix (e.g., `.py`) is only relevant for condition b

## Execution Checklist
- Does the path start with `sdk/tests/`? 
  - Yes → Select `@example/quality`
  - No → Check if any directory component is `generated`, `v2`, or `models` (at any depth)
    - Yes → Select `@example/sdk-tooling`
    - No → Select `@example/core`

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e
- The filename extension may affect final decision when multiple conditions apply
- Generated directories (`generated`) and versioning directories (`v2`) are treated as separate conditions

Current observations and environment feedback always override this skill.