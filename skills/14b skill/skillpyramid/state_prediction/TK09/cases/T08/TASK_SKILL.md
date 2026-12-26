# Valve Action Prediction for TK09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after opening a specific valve, based on comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its assigned tanks
2. Determine the comparison case (HIGH, EQUAL, LOW) between the assigned tanks
3. Apply the corresponding delta vector from valve-specific rules
4. Calculate new levels with zero-flooring

## Retrieved Lessons
- Valve action effects depend on comparison case (EQUAL/LOW/HIGH) between assigned tanks (state-prediction-tk09-h13)
- Delta vectors are fixed per valve and comparison case (state-prediction-tk09-h18)
- Changes must be applied simultaneously to all four tanks (state-prediction-tk09-h04)

## Execution Checklist
1. Identify valve V1 (tanks A and B)
2. Compare A and B:
   - Current levels: A=7, B=7 → EQUAL
3. Retrieve delta vector for V1-EQUAL case:
   - Based on H07: [0, 0, -1, 0] (A/B unchanged, C-1, D unchanged)
4. Apply changes:
   - A: 7 + 0 = 7
   - B: 7 + 0 = 7
   - C: 4 + (-1) = 3
   - D: 8 + 0 = 8
5. Floor negative values to 0 (not needed here)

## Cautions
- No explicit rules for V1-EQUAL in most trajectories; H07 is the only evidence
- Assume delta [0,0,-1,0] for V1-EQUAL based on H07 observation
- Verify with environment feedback if result seems unexpected

Current observations and environment feedback always override this skill.