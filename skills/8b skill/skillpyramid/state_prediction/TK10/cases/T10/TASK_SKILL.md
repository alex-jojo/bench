# Valve Operation Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening a specified valve (V1, V2, or V3) by applying predefined delta vectors based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. Compare the levels of connected tanks to determine the comparison case (HIGH, EQUAL, LOW).
3. Retrieve the delta vector for the valve-comparison pair from the rule table.
4. Apply the delta vector to all four tanks simultaneously with clamping to zero.

## Retrieved Lessons
- **Valve V1 (A & B):** 
  - **EQUAL (A = B):** Delta vector `[0, 0, 0, 0]` (no change to any tank)
- **Valve V2 (B & C):** 
  - **EQUAL (B = C):** Delta vector `[0, 0, 0, 0]` (no change to any tank)
- **Valve V3 (C & D):** 
  - **EQUAL (C = D):** Delta vector `[0, 0, 0, 0]` (no change to any tank)
- All deltas are applied simultaneously to all four tanks, with levels clamped to zero if negative.

## Execution Checklist
1. **Confirm Valve Identity:** Ensure the action is V1, V2, or V3.
2. **Determine Comparison Case:** 
   - For V1: Compare A and B
   - For V2: Compare B and C
   - For V3: Compare C and D
   - Use "EQUAL" when levels match.
3. **Retrieve Delta Vector:** 
   - V1 EQUAL → `[0, 0, 0, 0]`
   - V2 EQUAL → `[0, 0, 0, 0]`
   - V3 EQUAL → `[0, 0, 0, 0]`
4. **Apply Delta Vector:** 
   - Calculate `next_state[i] = max(0, before[i] + delta[i])` for all tanks.
   - Ensure all four tanks are updated simultaneously.

## Cautions
- Assumes rule tables are available for all valve-comparison pairs.
- Requires accurate comparison_case determination.
- Levels are clamped to zero if negative, even if the delta vector suggests otherwise.
- No partial updates; all deltas are applied at once.

Current observations and environment feedback always override this skill.