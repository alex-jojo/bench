# Valve Action Prediction for Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels [A, B, C, D] after opening a specific valve (V1, V2, or V3) based on the comparison state (HIGH, EQUAL, LOW) between its assigned tanks.

## Possible Strategies
1. Identify valve connections:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. Determine comparison state from input (EQUAL in this case)
3. Apply valve-specific change patterns:
   - For V2 and EQUAL: Increase the right tank (C) by 1, others remain unchanged
   - Clamp any negative values to zero

## Retrieved Lessons
- **valve-action-abstraction-tk01** establishes the general workflow for valve actions based on tank comparisons.
- **state-prediction-tk01-h06** confirms that for V2 and EQUAL comparisons, the right tank (C) increases by 1.
- **state-prediction-tk01-h03** and **state-prediction-tk01-h12** corroborate that V2 EQUAL changes only affect the right tank (C).

## Execution Checklist
1. Confirm valve assignment (V2 → B vs C)
2. Validate comparison state (EQUAL → B = C)
3. Apply change pattern:
   - B remains unchanged (4)
   - C increases by 1 (4 → 5)
   - A and D remain unchanged (7 and 6)
4. Ensure no negative values (all levels ≥ 0)

## Cautions
- This skill assumes fixed change patterns for valve-comparison pairs. Unobserved scenarios (e.g., V2 HIGH) require additional validation.
- Only the specified valve (V2) is active; other valves remain closed.
- Changes are applied atomically to all tanks simultaneously.

Current observations and environment feedback always override this skill.