# Valve Impact V2 High

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V2 with a HIGH comparison (B > C) based on deterministic valve rules and clamping logic.

## Possible Strategies
1. Identify V2's assigned tanks (B and C)
2. Evaluate B > C comparison
3. Apply V2's HIGH effect: decrease C by 1
4. Clamp C to 0 if negative
5. Output final levels [A, B, C, D]

## Retrieved Lessons
- **valve-impact-rules**: Defines V2's HIGH effect as C → -1
- **valve-impact-rules-framework**: Ensures only assigned tanks (B/C) are modified
- **state-prediction-tk07-h03**: Confirms V2 HIGH behavior (C decreases by 1)

## Execution Checklist
1. **Verify comparison**: Confirm B > C (current values: B=4, C=1)
2. **Apply valve effect**: 
   - C = 1 - 1 = 0
   - A and D remain unchanged
3. **Clamp values**: Ensure all tanks ≥ 0 (C=0 is valid)
4. **Output result**: [6, 4, 0, 5]

## Cautions
- Only applies to V2 valve with HIGH comparison (B > C)
- Assumes fixed effect per comparison type
- No commands are executed; logic is applied directly
- Current action_space is empty, so no environment interactions are performed
- Negative values are clamped to zero as required