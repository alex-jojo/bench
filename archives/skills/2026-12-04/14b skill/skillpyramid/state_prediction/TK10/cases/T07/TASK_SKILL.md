# Valve Action Prediction for V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for valve V1 activation, applying predefined level adjustments based on tank comparison (HIGH/EQUAL/LOW)

## Possible Strategies
Evaluate A vs B comparison, apply V1-specific adjustment patterns from observed trajectories, and clamp negative values to zero

## Retrieved Lessons
- tank-comparison-level-adjustment: Core logic for evaluating comparisons and applying base adjustments
- state-prediction-tk10-h08: V1-HIGH pattern (A+1, C-1, D+1)
- state-prediction-tk10-h04: Confirmed V1-HIGH pattern with B unchanged

## Execution Checklist
1. Confirm valve is V1 and comparison is HIGH (A > B)
2. Apply adjustment: 
   - A increases by 1
   - C decreases by 1
   - D increases by 1
   - B remains unchanged
3. Clamp any negative values to 0 (not needed here)
4. Return final levels [A+1, B, C-1, D+1]

## Cautions
- Only applies to V1-HIGH scenario
- Assumes no cross-valve interactions
- Does not handle untested comparison states (EQUAL/LOW for V1)
- Negative levels are clamped to 0 implicitly

Current observations and environment feedback always override this skill.