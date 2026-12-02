# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels after opening a valve based on the comparison between its assigned tanks, applying fixed effect rules for HIGH/EQUAL/LOW states.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Evaluate the comparison state (HIGH, EQUAL, or LOW) between the assigned tanks.
3. Apply the valve's fixed effect pattern based on the comparison.
4. Clamp any resulting tank level below zero to zero.

## Retrieved Lessons
- **Valve Effects Based on Comparison**: For V2 (B & C), when comparison is LOW (B < C), B decreases by 1 and D increases by 1.
- **Valve Effect Determination Based on Tank Comparison**: For V2 (B & C), when comparison is LOW, B decreases by 1 and C remains unchanged.
- **Valve Effects Inferred from Trajectory**: For V2 (B & C), when comparison is LOW, B decreases by 1 and C remains unchanged.

## Execution Checklist
1. **Identify Valve**: Confirm the valve to open (V2 in this case).
2. **Determine Assigned Tanks**: V2 affects B and C.
3. **Evaluate Comparison**: B (3) < C (6) → LOW.
4. **Apply Effect**: 
   - B decreases by 1 → 3 - 1 = 2.
   - D increases by 1 → 3 + 1 = 4.
5. **Clamp Values**: All levels are non-negative, so no changes needed.

## Cautions
- Comparison is strictly between the valve's assigned tanks.
- Effects are applied simultaneously to all affected tanks.
- Inconsistent rules for V2 in retrieved skills suggest further validation is needed, but this skill uses the most consistent rule for LOW comparison.