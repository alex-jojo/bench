# Predict Tank Levels After Opening V2 with LOW Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening valve V2 with a LOW comparison case, using predefined delta vectors based on tank comparisons.

## Possible Strategies
1. **Identify Valve**: Confirm the active valve is V2 (assigned to tanks B and C).  
2. **Compare Tanks**: Evaluate the comparison case (LOW) for tanks B and C.  
3. **Retrieve Delta Vector**: Use the delta vector for V2 and LOW comparison case.  
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector.  
5. **Clamp Values**: Ensure all tank levels are non-negative.  

## Retrieved Lessons
- **Valve V2 (B/C comparison)** with **LOW** (B < C) uses delta vector `[0, -1, +1, -1]` (from state-prediction-tk01-h02).  
- Delta vectors are applied consistently across all tanks, even if only two are involved.  
- Negative values are clamped to zero, not allowed to go below zero.  

## Execution Checklist
1. **Confirm Valve**: The action is V2 (assigned to tanks B and C).  
2. **Compare B and C**: Initial levels are B=2, C=5 → B < C → comparison_case = LOW.  
3. **Apply Delta Vector**: Use `[0, -1, +1, -1]` for V2 and LOW.  
4. **Update Tanks**:  
   - A: 9 + 0 = 9  
   - B: 2 + (-1) = 1  
   - C: 5 + 1 = 6  
   - D: 4 + (-1) = 3  
5. **Validate Results**: All values are non-negative → final state [9, 1, 6, 3].  

## Cautions
- Ensure the delta vector matches the valve and comparison case.  
- Clamp all tank levels to zero if negative.  
- This skill assumes the provided delta vector for V2 LOW is correct. If the environment provides conflicting data, update the delta vector accordingly.  

Current observations and environment feedback always override this skill.