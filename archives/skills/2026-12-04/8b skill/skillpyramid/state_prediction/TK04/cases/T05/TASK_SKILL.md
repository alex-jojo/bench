# Valve Comparison Effects

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks (A, B, C, D) after opening a valve (V1, V2, or V3) based on pre-existing comparisons between connected tanks, applying simultaneous adjustments and zero-bound constraints.

## Possible Strategies
1. Verify the comparison state between connected tanks (A-B for V1)
2. Apply valve-specific level adjustments for HIGH comparison:
   - Left tank decreases by 1
   - Right tank increases by 1
3. Enforce non-negative levels with zero-bound constraint

## Retrieved Lessons
- Use fixed four-tank changes for each comparison case with simultaneous adjustments
- Apply adjustments only to tanks connected by the opened valve
- Clamp values to zero if any tank's level drops below zero

## Execution Checklist
- Confirm valve action (V1, V2, or V3) and comparison result (HIGH/EQUAL/LOW)
- Identify connected tanks (A-B for V1, B-C for V2, C-D for V3)
- Apply adjustments based on comparison:
  - HIGH: Left tank -1, Right tank +1
  - EQUAL: Both tanks +1
  - LOW: Left tank +1, Right tank -1
- Simultaneously update all connected tanks
- Set any negative levels to zero

## Cautions
- Only the specified valve is active; others remain unchanged
- Adjustments are deterministic per comparison
- Zero is the minimum allowed level; negative values are set to zero
- Applies only to the connected tanks of the opened valve

Current observations and environment feedback always override this skill.