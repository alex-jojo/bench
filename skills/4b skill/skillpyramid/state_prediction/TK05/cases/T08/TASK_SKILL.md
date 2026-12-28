# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V3) based on the comparison case (LOW) and apply fixed delta vectors to the tanks.

## Possible Strategies
1. Identify the active valve (V3) and its associated tanks (C and D).  
2. Compare the levels of C and D to determine the comparison case (LOW).  
3. Retrieve the delta vector for V3 in the LOW case from the trajectory data.  
4. Apply the delta vector to all four tanks simultaneously.  
5. Clamp negative values to zero.  

## Retrieved Lessons
- **Valve-driven-tank-level-prediction**: Uses fixed delta vectors derived from comparison cases.  
- **State-prediction-tk05-h02**: Specifies that for V3 in LOW case, the delta is `[0, 0, +1, +1]`.  

## Execution Checklist
1. **Identify Valve**: Confirm the active valve is V3 (C and D).  
2. **Determine Comparison Case**: Compare C (4) and D (5) → C < D → **LOW**.  
3. **Retrieve Delta Vector**: Use `[0, 0, +1, +1]` for V3 in LOW case.  
4. **Apply Delta**:  
   - A: 5 + 0 = 5  
   - B: 4 + 0 = 4  
   - C: 4 + 1 = 5  
   - D: 5 + 1 = 6  
5. **Clamp Values**: All values are non-negative → no changes needed.  

## Cautions
- Delta vectors are based on trajectory data and may not generalize beyond observed cases.  
- Only the specified valve (V3) affects tanks C and D; other tanks (A, B) remain unchanged.  
- Ensure the comparison case is correctly analyzed (C < D → LOW).  
- If the delta vector is missing for a case, the skill relies on trajectory evidence (e.g., `state-prediction-tk05-h02`).  
Current observations and environment feedback always override this skill.