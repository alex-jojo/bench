# Valve Delta Prediction (TK03)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve, using comparison-based delta vectors.

## Possible Strategies
1. Confirm the valve (V2) is activated
2. Verify B and C tanks are EQUAL (6 vs 6)
3. Retrieve delta vector for V2-EQUAL case: [-1, 0, -1, 0]
4. Apply delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- Use delta vector [-1, 0, -1, 0] for V2-EQUAL cases (validated in state-prediction-tk03-h10)
- Apply delta to all four tanks regardless of direct connection
- Clamp values to zero after all updates

## Execution Checklist
1. **Confirm Valve**: Ensure action is V2
2. **Check Comparison**: Verify B (6) == C (6) for EQUAL case
3. **Apply Delta**:
   - A: 1 + (-1) = 0
   - B: 6 + 0 = 6
   - C: 6 + (-1) = 5
   - D: 8 + 0 = 8
4. **Clamp Values**: All values ≥ 0
5. **Output Result**: [0, 6, 5, 8]

## Cautions
- Ensure delta vector applies to all four tanks, not just connected ones
- Verify clamping after all updates
- This solution assumes the delta vector [-1, 0, -1, 0] for V2-EQUAL cases
Current observations and environment feedback always override this skill.