# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V1, V2, or V3) based on the comparison between the valve's associated tanks and fixed delta vectors.

## Possible Strategies
1. **Identify the valve** from the action input (e.g., "V1", "V2", or "V3").  
2. **Determine the comparison case** (HIGH, EQUAL, or LOW) between the valve's associated tanks.  
   - For V1: Compare tanks A and B.  
   - For V2: Compare tanks B and C.  
   - For V3: Compare tanks C and D.  
3. **Retrieve the delta vector** for the valve and comparison case from the environment's rule table (e.g., `rules[action][comparison_case]`).  
4. **Apply the delta vector** to all four tanks simultaneously:  
   - `next_state[i] = max(0, before[i] + delta[i])`.  
5. **Output the updated tank levels** after applying the delta.

## Retrieved Lessons
- **valve-driven-tank-level-prediction**: Provides the structural framework for predicting tank levels based on valve operations.  
- **state-prediction-tk05-h18**: Defines the delta vector for V1 (A/B) in HIGH comparison as `[-1, +1, 0, 0]`.  
- **state-prediction-tk05-h02**: Validates the logic of applying delta vectors simultaneously to all tanks.  

## Execution Checklist
1. **Validate the valve** (e.g., "V1") and ensure it matches the action input.  
2. **Compare the valve's associated tanks** (e.g., A=2, B=1 for V1 → HIGH).  
3. **Retrieve the delta vector** for the valve and comparison case (e.g., V1 HIGH → `[-1, +1, 0, 0]`).  
4. **Apply the delta vector** to all four tanks:  
   - A: `max(0, 2 + (-1)) = 1`  
   - B: `max(0, 1 + 1) = 2`  
   - C: `max(0, 7 + 0) = 7`  
   - D: `max(0, 8 + 0) = 8`  
5. **Output the final tank levels**: `[1, 2, 7, 8]`.  

## Cautions
- **Delta vector consistency**: If the delta vector is missing or inconsistent (e.g., V3's effect on non-assigned tanks), the prediction may fail.  
- **Clamping logic**: Always clamp results to non-negative values using `max(0, ...)`.  
- **Environment constraints**: This skill assumes fixed delta vectors exist for all comparison cases. If the environment defines different rules, the skill may not apply.  

Current observations and environment feedback always override this skill.