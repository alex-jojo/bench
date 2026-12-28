# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve (V1, V2, or V3) based on the comparison between its assigned tanks and predefined delta vectors.

## Possible Strategies
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D).  
2. **Determine Comparison Case**: Evaluate the relationship between the assigned tanks (EQUAL, HIGH, LOW) using the initial state.  
3. **Retrieve Delta Vector**: Use pre-defined rules for the valve and comparison case (e.g., `state-prediction-tk11-h05` for V1 EQUAL).  
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector.  
5. **Clamp Negative Values**: Ensure all tank levels are non-negative.  

## Retrieved Lessons
- **V1 EQUAL**: Delta `[-1, +1, 0, 0]` (from `state-prediction-tk11-h05`, `state-prediction-tk11-h08`).  
- **Valve Assignment Logic**: V1 affects A/B, V2 affects B/C, V3 affects C/D.  
- **Delta Application**: All tanks are updated simultaneously, even if only the valve’s assigned tanks are theoretically affected.  

## Execution Checklist
1. **Identify Valve**: Confirm the active valve is V1 (A/B).  
2. **Compare Assigned Tanks**: Check if A = B (EQUAL) in the initial state.  
3. **Retrieve Delta Vector**: Use `[-1, +1, 0, 0]` for V1 and EQUAL.  
4. **Apply Delta**:  
   - A: 9 - 1 = 8  
   - B: 9 + 1 = 10  
   - C: 6 + 0 = 6  
   - D: 4 + 0 = 4  
5. **Clamp Values**: All values are non-negative, so no changes needed.  

## Cautions
- Delta vectors are fixed per valve and comparison case; do not assume additional effects on unassigned tanks.  
- Comparison is based on the initial state before any changes.  
- Conflicting rules (e.g., V2 affecting D) in some trajectories may indicate data inconsistencies.  
- Always verify delta vectors against the latest evidence from `state-prediction-tk11-h05` and `state-prediction-tk11-h08`.  

Current observations and environment feedback always override this skill.