# Predict Tank Levels After Valve Action

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on predefined adjustment rules tied to tank comparisons.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the valve (V2 connects B and C).
2. **Compare Tank Levels**: Evaluate the relationship between connected tanks (B=7 vs C=6 → HIGH).
3. **Apply Valve Rules**: Use the fixed adjustment pattern for V2's HIGH comparison:
   - **C increases by 1**
   - **D decreases by 1**
   - **B remains unchanged**
4. **Simultaneous Adjustments**: Apply all changes at once, ensuring no tank level drops below zero.

## Retrieved Lessons
- **Valve V2 (B & C) HIGH Rule**: When B > C, C increases by 1, D decreases by 1, and B remains unchanged (confirmed by state-prediction-tk06-h08 and state-prediction-tk06-h13).
- **Clamping Levels**: Ensure all levels are ≥0 after adjustments (no clamping needed in this case).

## Execution Checklist
- **Input Validation**: Confirm initial levels [8, 7, 6, 7] and valve V2.
- **Comparison Check**: Verify B (7) > C (6) → HIGH.
- **Apply Adjustments**:
  - C = 6 + 1 = 7
  - D = 7 - 1 = 6
  - B and A remain unchanged.
- **Final Levels**: [A=8, B=7, C=7, D=6].

## Cautions
- Assumes valve rules are deterministic and apply simultaneously.
- No indirect tank effects beyond the specified rules.
- Valid only for the given comparison case (HIGH for V2).

Current observations and environment feedback always override this skill.