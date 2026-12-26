# Valve Impact Prediction for V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening valve V1 using pre-open comparison (HIGH/EQUAL/LOW) and apply deterministic four-tank changes per valve rules.

## Possible Strategies
1. Identify valve V1's assigned tanks (A/B) and compare their levels.
2. Apply V1's fixed four-tank change pattern based on the comparison result:
   - HIGH (A > B): B → -1, C → +1
   - EQUAL (A = B): A → +1, B → +1, D → -1
   - LOW (A < B): B → +1, C → -1
3. Clamp all tank levels to non-negative values after applying changes.

## Retrieved Lessons
- **valve-impact-rules**: Defines exact changes for V1 HIGH (B-1, C+1).
- **valve-impact-rules-framework**: Ensures deterministic, simultaneous tank changes.
- **state-prediction-tk07-h03**: Confirms V1 HIGH behavior via trajectory examples.

## Execution Checklist
1. **Compare assigned tanks**: Verify A (7) > B (5) → HIGH.
2. **Apply V1 HIGH changes**:
   - B: 5 → 4
   - C: 10 → 11
   - A and D remain unchanged.
3. **Clamp values**: All levels (7, 4, 11, 3) are non-negative.

## Cautions
- Only modify tanks A/B/C for V1. D remains unchanged.
- Changes apply simultaneously, not sequentially.
- Clamp negative values to zero if any tank drops below zero.
- Use this skill only for V1; other valves require separate logic.