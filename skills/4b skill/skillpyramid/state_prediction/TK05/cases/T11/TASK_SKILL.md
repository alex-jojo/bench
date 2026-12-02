# Valve V2 Effect Prediction (HIGH Comparison)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels after opening valve V2 with a HIGH comparison between tanks B and C.

## Possible Strategies
1. **Identify Valve and Assigned Tanks**: Valve V2 affects tanks B and C.
2. **Compare Assigned Tanks**: Determine if B > C (HIGH), B = C (EQUAL), or B < C (LOW).
3. **Apply Predefined Effect**: Based on the comparison, apply the valve's effect (e.g., C increases by 1 for HIGH).
4. **Clamp Values**: Ensure all tank levels remain non-negative after changes.

## Retrieved Lessons
- **Valve V2 (B-C)**: When **B > C (HIGH)**, **C increases by 1** (confirmed in trajectory H18).
- **Clamping**: If any tank level becomes negative, set it to zero.
- **No Cross-Valve Effects**: Only the specified valve's assigned tanks are affected.

## Execution Checklist
- **Current Levels**: [A, B, C, D] = [5, 9, 2, 9]
- **Valve**: V2 (B-C)
- **Comparison**: HIGH (B > C)
- **Apply Effect**: C increases by 1 → C = 2 + 1 = 3
- **Final Levels**: [A, B, C, D] = [5, 9, 3, 9]

## Cautions
- **Assumption**: The rule for V2 in HIGH comparison (C +1) is based on trajectory H18 and may not account for edge cases.
- **Clamping**: If any tank level drops below zero, it is set to zero. In this case, no clamping is needed.
- **Unresolved Cases**: Other comparisons (EQUAL, LOW) for V2 are not validated in this context.