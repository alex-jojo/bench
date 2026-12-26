# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on pre-opening comparisons between connected tanks.

## Possible Strategies
1. Verify the comparison status between connected tanks (A-B for V1, B-C for V2, C-D for V3)
2. Apply valve-specific adjustments based on comparison:
   - For LOW (left < right): Left tank +1, right tank -1
   - For EQUAL (left == right): Both tanks +1
   - For HIGH (left > right): Left tank -1, right tank +1
3. Simultaneously update all connected tanks for the valve
4. Clamp values to zero if any tank's level drops below zero

## Retrieved Lessons
- Use comparison results to determine valve adjustments with simultaneous tank modifications and zero-bound constraints
- Only the specified valve is active; others remain unchanged
- Adjustments are deterministic per comparison
- Zero is the minimum allowed level; negative values are set to zero
- Applies only to the connected tanks of the opened valve

## Execution Checklist
- Confirm comparison is between correct connected tanks (A-B for V1)
- Apply +1 to left tank and -1 to right tank for LOW comparison
- Ensure simultaneous updates to all connected tanks
- Clamp values to zero if any tank's level drops below zero
- Output updated tank levels [A, B, C, D] after the valve's effect

## Cautions
- Assume only specified valve activates
- Ensure all tanks remain non-negative after adjustments
- Verify comparison is between correct connected tanks
- No other valves are active during this operation

Current observations and environment feedback always override this skill.