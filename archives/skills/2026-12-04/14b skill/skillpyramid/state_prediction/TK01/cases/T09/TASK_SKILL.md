# Valve Action Prediction for Water Level Changes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on initial levels and the comparison state (HIGH, EQUAL, LOW) between the valve's assigned tanks.

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Determine comparison state (LOW means left tank < right tank)
3. Apply valve-specific delta rules for the detected comparison state
4. Clamp any negative levels to zero

## Retrieved Lessons
- From **state-prediction-tk01-h17**: When V2 is opened and B < C (LOW), B decreases by 1, C increases by 1, and D decreases by 1 (observed in multiple trajectories).
- From **valve-action-abstraction-tk01**: Changes are applied atomically to all affected tanks, with negative levels clamped to zero.
- From **state-prediction-tk01-h12**: V2's LOW case (B < C) affects B, C, and D with specific deltas.

## Execution Checklist
1. Confirm valve assignment: V2 connects B and C
2. Verify comparison state: LOW indicates B < C
3. Apply deltas:
   - B = max(0, B - 1)
   - C = C + 1
   - D = max(0, D - 1)
   - A remains unchanged
4. Clamp all tank levels to ≥ 0
5. Output final levels [A, B, C, D]

## Cautions
- Only the specified valve (V2) is activated; other valves remain inactive
- Delta rules are fixed per valve/comparison pair (e.g., V2 LOW affects B, C, D)
- Negative levels must be explicitly clamped to zero
- Rules are derived from observed trajectories and may not cover all edge cases

Current observations and environment feedback always override this skill.