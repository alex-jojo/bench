# Valve Action Prediction for TK10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve (V1, V2, or V3) based on tank comparisons (HIGH/EQUAL/LOW) and valve-specific adjustment rules.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D)
2. Compare the assigned tanks to determine HIGH/EQUAL/LOW
3. Apply valve-specific adjustment rules for the identified comparison state
4. Clamp any negative tank levels to 0

## Retrieved Lessons
- **tank-comparison-level-adjustment**: Core logic for evaluating comparisons and applying base adjustments
- **state-prediction-tk10-h08**: Contains V3 adjustment rules (LOW: no change; HIGH: unresolved)
- **state-prediction-tk10-h20**: Observed V3-LOW reduces D by 1; inferred V3-HIGH may increase D and decrease C

## Execution Checklist
1. Confirm valve assignment: V3 connects C and D
2. Compare C (7) and D (5) → HIGH (left > right)
3. Apply adjustment rules for V3-HIGH (inferred from pattern: C-1, D+1)
4. Calculate new levels:
   - A: 7 (unchanged)
   - B: 3 (unchanged)
   - C: 7 - 1 = 6
   - D: 5 + 1 = 6
5. Clamp any negative values to 0 (not needed here)

## Cautions
- Adjustment rules for V3-HIGH are not explicitly documented in retrieved skills
- Assumes no cross-tank interactions beyond valve's assigned tanks
- Unresolved cases (e.g., V3-HIGH) require fallback to logical inference

Current observations and environment feedback always override this skill.