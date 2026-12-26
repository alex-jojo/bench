# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and metadata in a prioritized hierarchy

## Possible Strategies
Evaluate file path components in strict order: 
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for any directory component containing `generated`, `v2`, or `models` (conditions c/d/e) AND filename ends with `.py` (condition f)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **hierarchical-path-to-team-assignment**: Evaluates path components in prioritized order for team assignment
- **CO-co11-h07**: Uses directory patterns and file metadata for ownership determination
- **CO-co11-h05**: Maps specific path components to team labels

## Execution Checklist
1. **Check Condition a**:
   - Split path on `/` and verify if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
   - If true, assign `@example/payments` and stop evaluation

2. **Check Condition b**:
   - If path does not satisfy condition a, check if it starts with `sdk/tests/`
   - If true, assign `@example/quality` and stop evaluation

3. **Check Condition c/d/e + f**:
   - If path does not satisfy a or b, scan all directory components for `generated`, `v2`, or `models` at any depth
   - If any of these are found AND filename ends with `.py`, assign `@example/sdk-tooling` and stop evaluation

4. **Default Assignment**:
   - If none of the above conditions are met, assign `@example/core`

## Cautions
- Strictly follow evaluation order (a > b > c/d/e + f)
- Default assignment only applies when no conditions match
- Generated/v2/models directories at any depth trigger condition 3
- If `payments` appears in non-`sdk/src/` paths, it does not trigger condition a

Current observations and environment feedback always override this skill.