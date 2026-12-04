# Valve Adjustment Prediction for TK02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on the comparison state (LOW, EQUAL, HIGH) between its assigned tanks.

## Possible Strategies
1. Identify valve-tank connections: V1 (A-B), V2 (B-C), V3 (C-D)
2. Compare relevant tanks to determine state (LOW, EQUAL, HIGH)
3. Apply adjustment patterns from observed rules:
   - For V1: 
     - HIGH (A > B) → decrease A by 1
     - LOW (A < B) → increase A by 1
   - For V2: 
     - LOW (B < C) → increase B by 1
     - HIGH (B > C) → decrease B by 1
   - For V3: 
     - HIGH (C > D) → increase C by 1
     - LOW (C < D) → decrease C by 1
4. Clamp values to zero if negative

## Retrieved Lessons
- From `valve-adjustment-based-on-tank-comparison`: Only the specified valve opens exactly once, and adjustments are based on comparison states between its assigned tanks.
- From `state-prediction-tk02-h06`: V1 decreases A by 1 when A is HIGH compared to B.
- From `state-prediction-tk02-h13`: V1 decreases A by 1 when A is HIGH compared to B.

## Execution Checklist
1. Confirm valve assignment: V1 connects A and B
2. Compare A (5) and B (2): A > B → HIGH
3. Apply adjustment: Decrease A by 1 (5 → 4)
4. Leave B, C, D unchanged: [4, 2, 7, 9]
5. Clamp values: All levels ≥ 0

## Cautions
- Adjustment patterns are based on observed rules but may not cover all edge cases (e.g., EQUAL comparisons)
- Only the specified valve (V1) is active; other valves remain closed
- Tank levels cannot be negative; set to zero if adjustments would cause them to drop below zero

Current observations and environment feedback always override this skill.