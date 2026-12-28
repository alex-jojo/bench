# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V1, V2, or V3) based on the comparison between the valve's associated tanks. Apply fixed delta vectors derived from the comparison case.

## Possible Strategies
1. **Identify the valve** (V1: A/B, V2: B/C, V3: C/D).  
2. **Compare the valve's associated tanks** to determine the comparison case (HIGH, EQUAL, or LOW).  
3. **Retrieve the delta vector** for the valve and comparison case from the rule table.  
4. **Apply the delta vector** to all four tanks simultaneously:  
   - `next_state[i] = max(0, before[i] + delta[i])`.  
5. **Output the updated tank levels** after applying the delta.

## Retrieved Lessons
- **Valve-driven-tank-level-prediction**: Delta vectors are applied to all tanks simultaneously, with negative values clamped to zero.  
- **State-prediction-tk05-h06**: For V3 (C/D) with EQUAL comparison, the delta is `[0, 0, 0, +1]`.  
- **State-prediction-tk05-h16**: Confirms the same delta for V3 EQUAL, with D increasing by 1 when C = D.  

## Execution Checklist
1. **Identify the valve**: Confirm the specified valve (V3 in this case).  
2. **Determine comparison_case**: Compare tanks C and D. Since C = D (9 = 9), the comparison is **EQUAL**.  
3. **Retrieve delta vector**: For V3 and EQUAL, the delta is `[0, 0, 0, +1]`.  
4. **Apply delta**:  
   - A: 8 + 0 = 8  
   - B: 8 + 0 = 8  
   - C: 9 + 0 = 9  
   - D: 9 + 1 = 10  
5. **Validate**: All values are non-negative, and only the specified valve (V3) is active.  

## Cautions
- Delta vectors are derived from observed trajectories and may not generalize beyond the tested cases.  
- Ensure the comparison_case is correctly determined before retrieving the delta.  
- If the delta vector is missing for a valve/comparison case, the skill cannot proceed without additional data.  

Current observations and environment feedback always override this skill.