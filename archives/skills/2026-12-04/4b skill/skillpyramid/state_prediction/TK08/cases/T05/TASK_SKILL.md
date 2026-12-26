# Valve Effect Prediction Skill (TK08-H01)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on pre-defined comparison-based effects. Specifically, for valve V3, apply changes based on the comparison between tanks C and D.

## Possible Strategies
1. Identify the valve's assigned tanks (C and D for V3).
2. Determine the comparison state (HIGH, EQUAL, or LOW) between the assigned tanks.
3. Apply the valve's pre-defined effect based on the comparison state.
4. Clamp all tank values to non-negative integers after applying changes.

## Retrieved Lessons
- **V3 (C-D):** When comparison is HIGH (C > D), C increases by 1 and D decreases by 1 (confirmed in state-prediction-tk08-h20 and state-prediction-tk08-h15).
- **Clamping:** Negative values are set to zero, though this is not required in this case.
- **Valve-Specific Effects:** Only the valve's assigned tanks (C and D) are modified; other tanks remain unchanged.

## Execution Checklist
- **Step 1:** Confirm valve is V3 and comparison is HIGH (C > D).
- **Step 2:** Apply C +1 and D -1.
- **Step 3:** Clamp values to zero if negative (not needed here).
- **Step 4:** Output final tank levels [A, B, C, D].

## Cautions
- Assumes pre-defined valve effects are consistent across instances.
- Requires exact comparison state matching (HIGH, EQUAL, or LOW).
- If comparison state is UNRESOLVED (e.g., EQUAL for V3), further evidence is needed.
- Only the valve's assigned tanks are modified; other tanks remain unchanged.

Current observations and environment feedback always override this skill.