# Valve V3 High-Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V3 with a HIGH comparison case (C > D) using predefined delta vectors.

## Possible Strategies
1. **Identify Valve**: Confirm the active valve is V3 (assigned to tanks C and D).  
2. **Compare Tanks**: Evaluate the comparison case (HIGH, EQUAL, LOW) for tanks C and D.  
3. **Retrieve Delta Vector**: Use the delta vector for V3 and HIGH comparison case.  
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector.  
5. **Clamp Values**: Ensure no tank level drops below zero.  

## Retrieved Lessons
- **Valve V3 (C/D)**:  
  - **HIGH (C > D)**: Delta vector `[1, 0, 1, 0]` (from state-prediction-tk01-h02).  
- **Delta Application**: Apply the vector to all tanks regardless of valve assignment (state-prediction-abstract-valve-rules).  
- **Clamping**: Negative values are clamped to zero (state-prediction-abstract-valve-rules).  

## Execution Checklist
1. **Confirm Valve**: The action is explicitly "V3".  
2. **Compare C and D**: Initial levels [5, 7, 6, 2] → C=6, D=2 → C > D → HIGH.  
3. **Apply Delta Vector**:  
   - A: 5 + 1 = 6  
   - B: 7 + 0 = 7  
   - C: 6 + 1 = 7  
   - D: 2 + 0 = 2  
4. **Clamp Values**: All values are non-negative.  

## Cautions
- Delta vectors depend on exact comparison case (HIGH, EQUAL, LOW).  
- Clamp values to zero after applying changes.  
- Use only the delta vector for the specified valve and comparison case.  

Current observations and environment feedback always override this skill.