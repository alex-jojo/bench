# Valve Effect Prediction for Tank 09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a valve based on pre-defined comparison-based effects.

## Possible Strategies
1. Identify the valve's assigned tanks (V3 affects C and D)
2. Compare the levels of the assigned tanks (C vs D)
3. Apply the valve's fixed effect based on the comparison result
4. Clamp negative values to zero

## Retrieved Lessons
- **Valve V3 (C & D):** When C > D (HIGH), C increases by 1 and D remains unchanged (supported by trajectory H06 and H08)
- **Comparison analysis:** Use HIGH, EQUAL, or LOW based on tank comparisons (from state-prediction-tk09-h04 and h08)
- **Fixed effect application:** Changes to all four tanks occur simultaneously, with no cross-valve interactions (from valve-effects-based-on-tank-comparisons)

## Execution Checklist
1. **Valve Identification:** Confirm valve V3 affects tanks C and D
2. **Comparison Evaluation:** 
   - Current levels: C=7, D=2 → C > D (HIGH)
3. **Effect Application:**
   - C increases by 1 → 7 → 8
   - D remains unchanged → 2
   - A and B remain unchanged → 8, 7
4. **Clamping:** All values are non-negative, no changes needed

## Cautions
- Assumes comparison-based effects are consistent across instances
- Inconsistent data in some trajectories (e.g., V2's effect on D) may require verification
- Only applies to the specified valve; other valves are inactive

Current observations and environment feedback always override this skill.