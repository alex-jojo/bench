# Valve Effect Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening valve V3, given initial levels and a comparison state (LOW, EQUAL, or HIGH) between tanks C and D.

## Possible Strategies
1. Identify valve V3's assigned tanks (C and D)
2. Compare C and D levels to determine the comparison state
3. Apply pre-defined change patterns for V3 based on the comparison state:
   - LOW (C < D): C decreases by 1, D increases by 1
   - EQUAL (C = D): D increases by 1
   - HIGH (C > D): Unresolved, but may involve different patterns
4. Ensure no tank level falls below zero after adjustments

## Retrieved Lessons
- From `state-prediction-tk01-h06`: When V3 is opened and C < D (LOW), C decreases by 1 and D increases by 1. This pattern was observed in multiple steps (e.g., step 6: C=4 < D=5 → C-1, D+1).
- From `state-prediction-tk01-h10`: For V3, LOW comparison results in C-1 and D+1 (observed in step 4: C=4 < D=5 → C-1, D+1).
- From `valve-action-abstraction-tk01`: Changes are applied atomically to all affected tanks, with non-negative clamping.

## Execution Checklist
1. Confirm the valve is V3 and the comparison state is LOW
2. Verify the initial levels: [A=6, B=4, C=3, D=8]
3. Apply the V3-LOW rule:
   - C = max(3 - 1, 0) = 2
   - D = 8 + 1 = 9
   - A and B remain unchanged
4. Return the updated levels: [6, 4, 2, 9]

## Cautions
- Only the specified valve (V3) is active; other valves have no effect
- Changes are applied simultaneously to all tanks
- Unobserved cases (e.g., HIGH for V3) may require additional validation
- Ensure no tank level falls below zero after adjustments

Current observations and environment feedback always override this skill.