# Valve Delta Application for V1 LOW Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening valve V1 with a LOW comparison by applying the correct delta vector to all four tanks in parallel, using clamping to ensure non-negative values.

## Possible Strategies
1. Confirm the valve action is V1.
2. Compare tanks A and B to verify the LOW condition (A < B).
3. Retrieve the delta vector for V1's LOW case from the rule table.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **Valve V1 (A and B) LOW case:** Delta vector is [-1, 0, +1, -1] (from state-prediction-tk10-h15).
- **Clamping Rule:** All tank levels must be set to zero if negative after applying deltas.

## Execution Checklist
- **Step 1: Confirm Valve**  
  Ensure the action is V1.  
- **Step 2: Validate Comparison**  
  Check A (1) < B (8) → LOW condition is satisfied.  
- **Step 3: Retrieve Delta Vector**  
  Use [-1, 0, +1, -1] for V1 LOW.  
- **Step 4: Apply Deltas**  
  A: 1 + (-1) = 0  
  B: 8 + 0 = 8  
  C: 8 + 1 = 9  
  D: 9 + (-1) = 8  
- **Step 5: Clamp Values**  
  All values are non-negative, no clamping needed.

## Cautions
- Ensure the delta vector is specific to V1's LOW case.
- Verify all four tanks are updated simultaneously.
- Clamp negative values to zero, even if not explicitly mentioned in the delta vector.

Current observations and environment feedback always override this skill.