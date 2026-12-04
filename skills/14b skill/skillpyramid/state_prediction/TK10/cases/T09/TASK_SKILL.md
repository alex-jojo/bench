# Valve Action State Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of all four tanks after opening valve V2, based on the comparison state (HIGH, EQUAL, or LOW) between its assigned tanks (B and C).

## Possible Strategies
1. Identify the valve's assigned tanks (B and C for V2)
2. Compare the levels of the assigned tanks to determine the comparison state (HIGH, EQUAL, or LOW)
3. Apply the predefined level adjustments for V2 and the identified comparison state
4. Clamp any negative tank levels to 0

## Retrieved Lessons
- **tank-comparison-level-adjustment**: Provides core logic for evaluating comparisons and applying base adjustments
- **state-prediction-tk10-h08**: Suggests valve-specific adjustment patterns for V2, including observed rules for EQUAL and LOW states
- **state-prediction-tk10-h16**: Indicates that for V2-HIGH (B > C), A increases by 1, B decreases by 1, C remains unchanged, and D decreases by 1

## Execution Checklist
1. Confirm the valve being opened is V2 and its assigned tanks are B and C
2. Compare the levels of tanks B and C:
   - If B > C → HIGH
   - If B == C → EQUAL
   - If B < C → LOW
3. Apply the following adjustments based on the comparison state:
   - **HIGH (B > C)**:
     - A increases by 1
     - B decreases by 1
     - C remains unchanged
     - D decreases by 1
   - **EQUAL (B == C)**:
     - B decreases by 1
     - D increases by 1
   - **LOW (B < C)**:
     - D increases by 1
4. Clamp any negative tank levels to 0
5. Return the updated levels of all four tanks [A, B, C, D]

## Cautions
- The rules for V2-HIGH are derived from trajectory H16 and may not be universally applicable
- If the comparison state is not HIGH, EQUAL, or LOW as defined, the rules may not apply
- Always verify that the adjustments are applied simultaneously to all tanks
- Negative tank levels must be clamped to 0

Current observations and environment feedback always override this skill.