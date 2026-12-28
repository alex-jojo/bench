# Valve V3 Low Comparison Tank Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 with a LOW comparison case (C < D), using fixed delta vectors derived from the benchmark rules.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V3 (assigned to tanks C and D).  
2. **Determine Comparison Case**: Compare tanks C and D. Since C=2 and D=3, the comparison is LOW.  
3. **Retrieve Delta Vector**: Use the rule table for V3 and LOW comparison case.  
4. **Apply Delta**: Update all four tanks using the delta vector.  
5. **Clamp Negative Values**: Ensure no tank level drops below zero.  

## Retrieved Lessons
- **Valve V3 LOW (C < D)**: Delta vector is `[0, 0, 0, 1]` (from `state-prediction-tk04-h06`).  
- **Clamp Values**: Use `max(0, before[i] + delta[i])` for all tanks.  

## Execution Checklist
- **Confirm Valve**: Action is V3.  
- **Compare Tanks**: C=2, D=3 → LOW.  
- **Apply Delta**:  
  - A: 8 + 0 = 8  
  - B: 2 + 0 = 2  
  - C: 2 + 0 = 2  
  - D: 3 + 1 = 4  
- **Clamp Values**: All values are non-negative.  

## Cautions
- Ensure the comparison is between tanks C and D for V3.  
- Verify the delta vector matches the specified comparison case.  
- If the delta vector is inconsistent across retrieved skills, prioritize the one directly tied to the benchmark's instance.  

Current observations and environment feedback always override this skill.