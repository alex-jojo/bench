# Valve V3 Equal State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 with an EQUAL comparison case between tanks C and D.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V3 (assigned to tanks C and D).  
2. **Determine Comparison Case**: Compare tanks C and D. If they are equal, use the EQUAL delta vector.  
3. **Apply Delta Vector**: Use the predefined delta for V3 and EQUAL case.  
4. **Clamp Values**: Ensure all tank levels are non-negative.  

## Retrieved Lessons
- **V3 EQUAL Delta**: From `state-prediction-tk09-h02`, the delta for V3 and EQUAL is `[-1, -1, +1, 0]`.  
- **Comparison Logic**: Tanks C and D must be compared before applying the delta.  
- **State Transformation**: Apply all delta changes simultaneously and clamp negative values to zero.  

## Execution Checklist
1. **Confirm Valve**: The action is explicitly "V3".  
2. **Check Comparison**: Tanks C (1) and D (1) are equal → comparison_case = EQUAL.  
3. **Apply Delta**:  
   - A: 5 + (-1) = 4  
   - B: 2 + (-1) = 1  
   - C: 1 + 1 = 2  
   - D: 1 + 0 = 1  
4. **Validate Results**: All values are non-negative → no clamping needed.  

## Cautions
- Delta vectors depend on hidden rule tables; results are sensitive to comparison_case accuracy.  
- Discrepancies in other skills (e.g., `state-prediction-tk09-h19`) may reflect unresolved cases, but this skill uses the most directly supported rule from `state-prediction-tk09-h02`.  
- Always prioritize the provided `action_space` and `initial_observation` over external assumptions.  

Current observations and environment feedback always override this skill.