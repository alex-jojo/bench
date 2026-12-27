# Codeowners Path Analyzer

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path structure using prioritized directory and filename conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b)
2. Check for `v2` directory component (condition d)
3. Check for `payments` directory (condition a)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **CO-co08-h01**: If the path contains a `v2` directory, the team is `@example/core`. This takes precedence over other conditions.
- **CO-co08-h15**: Paths starting with `sdk/tests/` are assigned to `@example/quality`, but `v2` overrides this.
- **CO-co08-h09**: Use directory structure analysis to evaluate conditions in strict order (a > b > c > d > e > f).

## Execution Checklist
1. **Check path start**: Does the path start with `sdk/tests/`?  
   - Yes → Team: `@example/quality` (but check for `v2` first)
2. **Check for `v2`**: Does the path contain a `v2` directory?  
   - Yes → Team: `@example/core` (takes precedence over `sdk/tests/`)
3. **Check for `payments`**: Is there a `payments` directory immediately after `sdk/src/` or `sdk/tests/`?  
   - No → Proceed to default
4. **Default**: If no conditions match, assign to `@example/core`

## Cautions
- `v2` directory takes precedence over `sdk/tests/` when both are present.
- Ensure conditions are evaluated in strict order: `a > b > c > d > e > f`.
- `payments` directory must be immediately after `sdk/src/` or `sdk/tests/`.
- `generated`, `v2`, and `models` can appear at any depth.

Current observations and environment feedback always override this skill.