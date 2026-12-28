# Valve Delta Application for Tank 06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve based on tank comparisons and predefined delta vectors.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D)
2. Compare the left and right tanks in the valve's assigned pair
3. Apply the delta vector based on the comparison case (LOW, EQUAL, or HIGH)
4. Update all four tanks simultaneously with the delta vector
5. Clamp negative values to zero

## Retrieved Lessons
- For V1 (A/B) in LOW comparison case: Delta vector [1, 0, 0, 0] (from state-prediction-tk06-h01)
- Valve delta vectors must align with assigned tanks (valve-delta-rule-inference)
- Comparison cases must be evaluated in the order of assigned tanks (valve-delta-rule-inference-framework)

## Execution Checklist
1. Confirm valve is V1 (assigned to tanks A and B)
2. Evaluate comparison between A (6) and B (7): A < B → LOW case
3. Apply V1 LOW delta vector [1, 0, 0, 0]
4. Calculate new levels:
   - A: max(0, 6 + 1) = 7
   - B: max(0, 7 + 0) = 7
   - C: max(0, 3 + 0) = 3
   - D: max(0, 1 + 0) = 1
5. Verify all values are non-negative

## Cautions
- Other valves (V2/V3) may have inconsistent delta vectors across different comparison cases
- This solution relies on the verified V1 LOW case delta vector from state-prediction-tk06-h01
- Always verify delta vectors match the valve's assigned tanks
- Current observations and environment feedback always override this skill