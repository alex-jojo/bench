# Predict Water Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve based on comparison rules between connected tanks.

## Possible Strategies
1. Verify the comparison status between the valve's connected tanks (B vs C for V2).
2. Apply the predefined adjustments for the HIGH comparison case for V2.
3. Calculate new levels for all four tanks, ensuring non-negative values.

## Retrieved Lessons
- Use the comparison between connected tanks (B and C) to determine the effect of opening V2.
- Apply the rule: when B > C (HIGH), B increases by 1 and C decreases by 1. Clamp C to zero if negative.
- Other tanks (A and D) remain unchanged as per the valve's effect rules.

## Execution Checklist
- Confirm the initial levels: [A, B, C, D] = [8, 8, 0, 9].
- Validate the comparison: B (8) > C (0) → HIGH.
- Apply V2's HIGH effect: B increases by 1 (8 → 9), C decreases by 1 (0 → -1 → 0).
- Ensure A and D remain unchanged: A = 8, D = 9.
- Output final levels: [8, 9, 0, 9].

## Cautions
- Ensure the comparison is evaluated correctly between the connected tanks before applying adjustments.
- Clamp all tank levels to zero if negative after applying changes.
- Only the specified valve (V2) affects the tanks; other valves remain inactive.
Current observations and environment feedback always override this skill.