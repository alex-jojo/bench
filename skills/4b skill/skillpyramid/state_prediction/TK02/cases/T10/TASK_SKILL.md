# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison between the assigned tanks before the valve opens.

## Possible Strategies
1. **Identify the valve** from the action parameter.
2. **Determine the comparison case** by comparing the relevant tanks before the valve opens.
3. **Retrieve the delta vector** for the valve and comparison case from the rules.
4. **Apply the delta vector** to all four tanks simultaneously.
5. **Clamp negative values** to zero after applying the delta.

## Retrieved Lessons
- **V1 (A/B) HIGH**: A decreases by 1, B remains the same (from state-prediction-tk02-h18).
- **V2 (B/C) HIGH**: B decreases by 1, C remains the same (from state-prediction-tk02-h18).
- **V3 (C/D) LOW**: C decreases by 1, D remains the same (from state-prediction-tk02-h18).

## Execution Checklist
1. **Identify Valve**: The action is "V1", so focus on tanks A and B.
2. **Determine Comparison Case**: Compare A (5) and B (2). Since A > B, the comparison is **HIGH**.
3. **Retrieve Delta Vector**: For V1 HIGH, the delta is **[-1, 0, 0, 0]** (from state-prediction-tk02-h18).
4. **Apply Delta**: 
   - A: 5 - 1 = 4
   - B: 2 + 0 = 2
   - C: 7 + 0 = 7
   - D: 9 + 0 = 9
5. **Clamp Negative Values**: All values are non-negative, so no changes are needed.

## Cautions
- Assumes delta vectors are pre-defined; environment feedback may override calculations.
- Conflicting rules in retrieved skills (e.g., state-prediction-tk02-h01) may require further validation.
- Always verify the delta vector against the current observation and environment feedback.