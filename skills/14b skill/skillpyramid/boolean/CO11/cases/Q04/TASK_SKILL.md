# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and metadata in a prioritized hierarchy

## Possible Strategies
Evaluate path components in strict priority order: 
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for any directory component containing `generated`, `v2`, or `models` (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **hierarchical-path-to-team-assignment**: Provides framework for prioritized path evaluation
- **CO-co11-h05**: Confirms test paths (`sdk/tests/`) map to `@example/quality`
- **CO-co11-h17**: Shows paths with `v2`/`models` and `.py` can map to `@example/core` in some cases
- **CO-co11-h07**: Indicates `sdk/tests/` paths with `v2`/`models` may map to `@example/core` when combined with `.py`

## Execution Checklist
1. Split the file path on `/` to analyze components
2. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
   - If true, assign `@example/payments`
3. Check if path starts with `sdk/tests/` (condition b)
   - If true, assign `@example/quality`
4. Check for any directory component containing `generated`, `v2`, or `models` (conditions c/d/e)
   - If true, assign `@example/sdk-tooling`
5. If none of the above apply, assign `@example/core` by default

## Cautions
- Strictly follow evaluation order (a > b > c/d/e > default)
- Do not analyze filename content or business purpose
- Ensure directory depth checks are properly implemented for c/d/e
- Conflicting examples (e.g., CO-co11-h17) suggest potential rule exceptions, but follow stated rules unless explicitly overridden by current feedback

Current observations and environment feedback always override this skill.