# Valve Action Prediction for V1 (EQUAL)

This skill predicts tank levels after opening valve V1 when the comparison case is EQUAL, using standardized delta application logic.

## Purpose
Calculate new tank levels after opening valve V1 with EQUAL comparison case between tanks A and B, applying pre-defined delta vector to all four tanks simultaneously.

## Possible Strategies
1. Confirm valve action is V1
2. Verify EQUAL comparison case between A and B
3. Apply delta vector for V1 EQUAL case to all tanks
4. Clamp negative values to zero

## Retrieved Lessons
- apply-delta-vector-based-on-comparison (standardized delta application for all tanks)
- state-prediction-tk06-h13 (shared delta logic for valve actions)

## Execution Checklist
1. **Confirm Valve**: Ensure action is V1 (valve connecting A ↔ B)
2. **Verify Comparison**: Check A and B are equal (6 == 6)
3. **Apply Delta**: Use delta vector for V1 EQUAL case [0, 0, 0, 0] (no change)
4. **Clamp Values**: Ensure all tanks ≥ 0 (already satisfied)
5. **Output Result**: [6, 6, 6, 1]

## Cautions
- Delta vector for V1 EQUAL case is assumed based on missing rule data
- Ensure comparison case matches before applying deltas
- No tank level drops below zero

Current observations and environment feedback always override this skill.