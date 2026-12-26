# Valve Effects Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Models how valve operations depend on comparisons between assigned tanks, with changes applied simultaneously and clamped to zero if negative.

## Possible Strategies
Use the comparison result (HIGH/EQUAL/LOW) between tanks connected to the active valve to determine the fixed four-tank change pattern for that valve.

## Retrieved Lessons
- **valve-effects-based-on-tank-comparisons**: Defines the workflow for applying valve effects based on tank comparisons.
- **state-prediction-tk10-h13**: Provides specific rules for valve effects, including a conflict for V3 LOW comparison.
- **state-prediction-tk10-h12**: Describes rules for valve effects but notes inconsistencies in data.

## Execution Checklist
1. **Identify tanks connected to the active valve**: V3 is connected to tanks C and D.
2. **Determine the comparison result**: C (4) < D (7) → LOW.
3. **Apply the pre-defined valve effect**: For V3 with LOW comparison, the effect is [0, 0, 0, -1] (based on the skill's workflow).
4. **Calculate new tank levels**: 
   - A remains 4 (no change)
   - B remains 6 (no change)
   - C remains 4 (no change)
   - D decreases by 1 → 7 - 1 = 6
5. **Clamp negative values to zero**: All values are non-negative, so no changes needed.

## Cautions
- Exact valve effects depend on pre-defined rules not provided in this context; use comparison result as the sole decision factor.
- Conflicting data in retrieved skills may require further validation, but the problem states fixed effects for each comparison case.
- Ensure the comparison is between the valve's assigned tanks (C and D for V3).