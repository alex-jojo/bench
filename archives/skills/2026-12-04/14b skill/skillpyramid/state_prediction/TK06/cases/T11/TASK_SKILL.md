# Valve-3 State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in tanks A, B, C, D after opening valve V3, based on the comparison state of tanks C and D (HIGH, EQUAL, or LOW).

## Possible Strategies
1. Identify valve assignment: V3 connects tanks C and D.
2. Compare C and D levels to determine the state (HIGH, EQUAL, LOW).
3. Apply the predefined change pattern for V3's HIGH state:
   - Increase B by 1
   - Decrease C by 1
   - Increase D by 1
   - Leave A unchanged
4. Clamp any negative levels to zero.

## Retrieved Lessons
- **state-prediction-tk06-h05** confirms that when C is HIGH compared to D, opening V3 increases B by 1, decreases C by 1, and increases D by 1 (e.g., [7,6] → [8,6,6,7]).
- **valve-driven-state-prediction-pattern** establishes the general schema for applying valve-specific changes based on comparison states.

## Execution Checklist
1. Confirm the valve is V3 and the comparison state is HIGH (C > D).
2. Apply the following changes:
   - A: No change
   - B: +1
   - C: -1
   - D: +1
3. Ensure all levels remain nonnegative (clamp to 0 if necessary).
4. Return the updated [A, B, C, D] levels.

## Cautions
- No explicit rules for V3's EQUAL or HIGH states were observed in some retrieved skills; this pattern is inferred from H05's confirmed example.
- Assume only the specified valve (V3) operates; other valves remain inactive.
- Changes to all tanks occur simultaneously.

Current observations and environment feedback always override this skill.