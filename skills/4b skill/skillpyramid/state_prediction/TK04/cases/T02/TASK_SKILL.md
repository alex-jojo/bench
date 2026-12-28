# Valve V1 Equal Prediction for Tank System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 with an EQUAL comparison between tanks A and B.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V1 (assigned to tanks A and B).
2. **Determine Comparison Case**: Compare tanks A and B. Since they are equal (2 == 2), the comparison case is EQUAL.
3. **Retrieve Delta Vector**: Use the delta vector for V1 in EQUAL case from retrieved skills. 
4. **Apply Delta to Tanks**: Update all four tanks using the delta vector, clamping negative values to zero.

## Retrieved Lessons
- **Valve Comparison Logic**: Use HIGH, EQUAL, or LOW based on tank levels (valve-comparison-rule-inference-tk04).
- **Delta Retrieval**: Fetch delta vector for V1/EQUAL from state-prediction-tk04-h02 (delta: [-1, 0, +1, 0]).
- **Simultaneous Application**: Apply delta to all tanks and clamp values (state-prediction-tk04-h11).

## Execution Checklist
- **Confirm Valve**: Action is V1.
- **Compare Tanks A and B**: Levels are equal (2 == 2), so comparison case is EQUAL.
- **Apply Delta Vector**: Use delta [-1, 0, +1, 0] for V1/EQUAL.
- **Update Tanks**:
  - A: max(0, 2 + (-1)) = 1
  - B: max(0, 2 + 0) = 2
  - C: max(0, 1 + 1) = 2
  - D: max(0, 2 + 0) = 2
- **Resulting State**: [1, 2, 2, 2]

## Cautions
- Assumes delta vector [-1, 0, +1, 0] for V1/EQUAL is valid (from state-prediction-tk04-h02).
- Delta may affect non-assigned tanks (C and D), which is unverified.
- Current environment feedback always overrides this skill.