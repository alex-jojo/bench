# Predict Valve Effect Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve with a given comparison case between its connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V2 connects B and C)
2. Verify the comparison case (B < C) from the initial state
3. Retrieve the delta vector for V2 with LOW comparison case
4. Apply the delta vector to all four tanks simultaneously

## Retrieved Lessons
- **Valve V2 LOW Delta**: Based on state-prediction-tk01-h12, the delta vector for V2 with LOW comparison is [0, -1, +1, 0]. This means:
  - Tank B decreases by 1
  - Tank C increases by 1
  - Tanks A and D remain unchanged
- **Clamping to Zero**: Ensure all resulting levels are non-negative (already satisfied in this case)

## Execution Checklist
1. **Identify Valve Connections**: V2 connects tanks B and C
2. **Determine Comparison Case**: 
   - Compare B (2) and C (5) → B < C → LOW
3. **Apply Delta Vector**: 
   - A: 9 + 0 = 9
   - B: 2 - 1 = 1
   - C: 5 + 1 = 6
   - D: 4 + 0 = 4
4. **Verify Non-Negative Values**: All values are non-negative

## Cautions
- Ensure comparison is evaluated before any changes
- Apply all deltas simultaneously to maintain consistency
- Clamp results to zero if negative (not needed in this case)

Current observations and environment feedback always override this skill.