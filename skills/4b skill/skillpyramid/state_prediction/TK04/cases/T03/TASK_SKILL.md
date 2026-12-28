# Valve Action Prediction for Tank System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a single valve based on comparison cases and fixed delta vectors.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Determine the comparison case between the valve's assigned tanks
3. Retrieve the delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks
5. Clamp values to zero

## Retrieved Lessons
- Use the valve-comparison-rule-inference-tk04 skill to determine delta vectors based on comparison cases
- For valve V3 and HIGH comparison case (C > D), the delta vector is [0, 0, 0, 1] (from state-prediction-tk04-h06 and state-prediction-tk04-h11)

## Execution Checklist
1. Identify the specified valve (V3 in this case)
2. Compare the valve's assigned tanks (C and D): [6, 3] → HIGH
3. Retrieve delta vector for V3 and HIGH comparison case: [0, 0, 0, 1]
4. Apply delta vector to tanks A-D: [2+0, 3+0, 6+0, 3+1] → [2, 3, 6, 4]
5. Clamp values to zero: All values are non-negative, so no changes needed

## Cautions
- Ensure the comparison case is correctly determined between the valve's assigned tanks
- Verify delta vectors match the valve's rules for the specific comparison case
- Always clamp values to zero after applying deltas
- Delta vectors apply to all four tanks regardless of valve assignment
- Conflicting delta rules (e.g., V2 affecting non-assigned tanks) may indicate data inconsistencies