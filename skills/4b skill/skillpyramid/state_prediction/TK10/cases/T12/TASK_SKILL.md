# Valve Effects Based on Equal Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels after opening a valve when the assigned tanks are equal in comparison, applying fixed changes to relevant tanks and clamping values to non-negative.

## Possible Strategies
1. Identify the valve's assigned tanks (V3: C and D)
2. Evaluate the comparison between the assigned tanks (EQUAL)
3. Apply the predefined effect for EQUAL comparison (D decreases by 1)
4. Clamp all tank levels to zero if negative

## Retrieved Lessons
- **valve-effects-based-on-tank-comparisons**: Comparison-driven effects apply to valve's assigned tanks
- **state-prediction-tk10-h01**: For V3 (C/D), EQUAL comparison causes D to decrease by 1
- **state-prediction-tk10-h13**: EQUAL comparison for V3 results in D decreasing by 1

## Execution Checklist
- Confirm valve is V3 (assigned to C and D)
- Verify comparison between C and D is EQUAL
- Apply effect: D decreases by 1
- Update all tanks simultaneously
- Clamp values to zero if negative

## Cautions
- Only the specified valve (V3) is active
- Changes are applied to the two tanks connected to the valve (C and D)
- Negative tank levels are clamped to zero
- Current observations and environment feedback always override this skill