# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify files into one of four teams based on structured directory patterns and metadata.

## Possible Strategies
Evaluate file path components in a strict priority hierarchy:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`
2. Check if the path starts with `sdk/tests/`
3. Check for any directory component containing `generated`, `v2`, or `models`
4. Default to `@example/core` if none match

## Retrieved Lessons
- **hierarchical-path-to-team-assignment**: Evaluates directory patterns in a strict priority order (a > b > c/d/e > f)
- **CO-co11-h05**: Confirms `sdk/tests/` paths map to `@example/quality` even with `v2` directories
- **CO-co11-h17**: Shows that `v2`/`models` + `.py` files may map to `@example/core` under certain conditions

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If true, assign `@example/payments`
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If true, assign `@example/quality`
3. **Check condition c/d/e**: Does any directory component contain `generated`, `v2`, or `models`?
   - If true, assign `@example/sdk-tooling`
4. **Default**: Assign `@example/core`

## Cautions
- Strict evaluation order is required (a > b > c/d/e)
- `@example/core` is only used when no other conditions match
- Conflicting examples exist in retrieved skills (e.g., `v2`/`models` + `.py` files may map to `@example/core` in some cases)
- Avoid assuming label mappings not explicitly defined in rules

Current observations and environment feedback always override this skill.