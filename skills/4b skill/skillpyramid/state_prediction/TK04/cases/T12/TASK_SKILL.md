# Predict Tanks After V2 Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening valve V2 based on the comparison between tanks B and C.

## Possible Strategies
1. Compare the current levels of tanks B and C to determine the comparison state (HIGH, EQUAL, or LOW)
2. Apply V2's fixed four-tank change based on the comparison state:
   - HIGH (B > C): B decreases by 1, C increases by 1
   - EQUAL (B = C): B and C both increase by 1
   - LOW (B < C): D increases by 1, B and C remain unchanged
3. Apply all changes simultaneously to the four tanks
4. Clamp any resulting tank levels to zero if they go below zero

## Retrieved Lessons
- V2's effect depends exclusively on the comparison between B and C tanks
- Changes are applied simultaneously to all affected tanks
- Zero-padding is required for any tank levels that drop below zero

## Execution Checklist
1. Compare current B (8) and C (3) levels: B > C → HIGH comparison state
2. Apply V2's HIGH effect:
   - B: 8 → 7 (decrease by 1)
   - C: 3 → 4 (increase by 1)
   - A and D remain unchanged
3. Calculate resulting levels: [2, 7, 4, 5]
4. Verify all levels are non-negative (no clamping needed)

## Cautions
- This skill assumes the comparison state is valid (HIGH/EQUAL/LOW)
- No commands are executed as the action_space is empty
- The solution is purely logical and does not require environment interaction
- The prediction is based on the provided before state and comparison