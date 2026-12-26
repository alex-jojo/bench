# Valve Effects Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a valve based on the comparison of its assigned tanks.

## Possible Strategies
1. Identify the tanks connected to the valve (V1: A/B, V2: B/C, V3: C/D)
2. Compare the relevant tanks before opening the valve
3. Apply the valve's effect based on the comparison result
4. Clamp all tank levels to non-negative values

## Retrieved Lessons
- Valve V3 (C/D) increases C by 1 when C > D (HIGH)
- Valve effects are strictly tied to the comparison between its assigned tanks
- Only the specified valve's effect is applied; other valves remain inactive

## Execution Checklist
1. Confirm valve is V3 (C/D)
2. Compare C and D values before opening:
   - C = 10, D = 3 → C > D (HIGH)
3. Apply V3's effect for HIGH comparison:
   - C increases by 1 → 10 + 1 = 11
   - D remains unchanged → 3
4. Update all tanks:
   - A = 2 (unchanged)
   - B = 1 (unchanged)
   - C = 11
   - D = 3
5. Clamp all values to ≥ 0 (no changes needed)

## Cautions
- Ensure comparison is between correct tanks (C and D for V3)
- Verify valve effect mapping exists for the comparison type (HIGH)
- Only apply changes for the specified valve (V3)
- No cross-valve interactions or indirect effects
- Current observations and environment feedback always override this skill