# Valve V1 Low Prediction (TK04)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening valve V1 with a LOW comparison case, based on pre-defined delta rules.

## Possible Strategies
1. **Identify Valve**: Confirm the specified valve is V1 (assigned to tanks A and B).
2. **Determine Comparison Case**: Compare tanks A and B. Since A=2 < B=5, the comparison is LOW.
3. **Retrieve Delta Vector**: Use the rule table for V1 with LOW comparison case. Delta vector is [0, 0, 0, 1].
4. **Apply Delta to Tanks**: Update all four tanks simultaneously using the delta vector.
5. **Clamp Negative Values**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **valve-comparison-rule-inference-tk04**: Delta vectors are derived from comparison cases and valve assignments.
- **state-prediction-tk04-h06**: For V1 LOW, delta is [0, 0, 0, 1].

## Execution Checklist
- **Step 1**: Confirm valve is V1.
- **Step 2**: Compare A (2) and B (5). Since A < B, comparison is LOW.
- **Step 3**: Apply delta vector [0, 0, 0, 1] for V1 LOW.
- **Step 4**: Update tanks: A=2+0=2, B=5+0=5, C=7+0=7, D=5+1=6.
- **Step 5**: All values are non-negative, so no clamping is needed.

## Cautions
- Delta vectors depend on benchmark-specific rules; always verify comparison case alignment.
- Conflicting delta rules (e.g., between h06 and h11) may exist but are resolved by the trajectory-specific rules in h06.
- The delta vector applies to all four tanks, not just the assigned ones (A/B), as per the rule table.

Current observations and environment feedback always override this skill.