# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership label in the @example namespace.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e/f) to determine ownership, prioritizing direct module matches before falling back to broader patterns.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritize direct module matches in path structure (e.g., `payments` immediately after `sdk/src/` or `sdk/tests/`)
- **ordered-path-team-assignment**: Use sequential condition evaluation for ownership determination
- **CO-co03-h13**: Confirm that paths starting with `sdk/tests/payments/` are owned by `@example/payments` regardless of deeper directories or file extensions

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If yes: Assign `@example/payments` immediately (this takes precedence over all other conditions)
   - If no: Proceed to next condition

2. **Check Condition b**: Does the path start with `sdk/tests/`?  
   - If yes: Check for `generated`, `v2`, or `models` directories **and** `.py` extension (conditions c/d/e/f)
     - If found: Assign `@example/sdk-tooling`
     - If not found: Assign `@example/quality`
   - If no: Proceed to next condition

3. **Check Conditions c/d/e/f**: Does any directory component contain `generated`, `v2`, or `models` **and** does the filename end with `.py`?  
   - If yes: Assign `@example/sdk-tooling`
   - If no: Proceed to default

4. **Default Assignment**: If none of the above conditions are met, assign `@example/core`

## Cautions
- Avoid assuming team ownership based on filename content alone (e.g., "test" in filename does not imply `@example/quality`)
- Ensure condition evaluation order is strictly followed (a > b > c/d/e/f)
- Verify that directory depth doesn't override immediate parent matches (e.g., `payments` in immediate parent takes precedence over deeper `models` directories)
- `@example/payments` applies to both `sdk/src/payments/` and `sdk/tests/payments/` paths

Current observations and environment feedback always override this skill.