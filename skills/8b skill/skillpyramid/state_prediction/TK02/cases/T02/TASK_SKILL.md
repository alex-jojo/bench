# Valve Equal Delta V2 Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening valve V2 with an EQUAL comparison case.

## Possible Strategies
1. Confirm valve action is V2
2. Validate comparison_case is EQUAL based on before state
3. Retrieve delta vector for V2-EQUAL from rules
4. Apply delta to all four tanks simultaneously

## Retrieved Lessons
- **Valve V2 (B-C) EQUAL**: Delta = [0, 0, 0, 0] (confirmed in state-prediction-tk02-h04 and state-prediction-tk02-h05)
- **Delta Application**: All four tanks receive the full delta vector simultaneously
- **Clamping**: Resulting levels must be non-negative (set to zero if below)

## Execution Checklist
1. **Confirm Valve Action**: Ensure action is "V2" (given in task instruction)
2. **Check Comparison Case**: Verify B equals C in initial state [6,4,4,1] (4 = 4 → EQUAL)
3. **Apply Delta Vector**: Use [0, 0, 0, 0] for V2-EQUAL case
4. **Calculate New Levels**:
   - A: 6 + 0 = 6
   - B: 4 + 0 = 4
   - C: 4 + 0 = 4
   - D: 1 + 0 = 1
5. **Clamp Values**: All values are already non-negative

## Cautions
- Ensure delta vector applies to all tanks, even if not directly connected
- Maintain non-negative values by clamping to zero
- Verify comparison case matches the observed state before applying delta
- This skill assumes the delta vector [0, 0, 0, 0] for V2-EQUAL based on retrieved evidence; other cases may require additional validation

Current observations and environment feedback always override this skill.