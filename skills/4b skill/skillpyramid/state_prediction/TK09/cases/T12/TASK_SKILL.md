# Valve V3 Low State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 with a LOW comparison case.

## Possible Strategies
1. Identify the specified valve (V3).  
2. Compare tanks C and D (assigned to V3) to determine the comparison case (LOW).  
3. Apply the fixed delta vector for V3 and LOW comparison case.  
4. Clamp all tank levels to zero if negative.  

## Retrieved Lessons
- **V3 LOW delta**: Based on trajectory H19, the delta vector is `[-1, 0, 0, +1]` (A decreases by 1, D increases by 1).  
- **Consistency check**: Trajectory H20 shows conflicting cases, but H19 provides a clear, consistent rule for V3 LOW.  
- **Zero-clamping**: All updates are applied simultaneously, with tanks capped at 0 if negative.  

## Execution Checklist
1. Confirm valve is V3.  
2. Evaluate tanks C and D: since C=1 < D=5, comparison is LOW.  
3. Apply delta vector `[-1, 0, 0, +1]` to all tanks:  
   - A: 4 - 1 = 3  
   - B: 5 + 0 = 5  
   - C: 1 + 0 = 1  
   - D: 5 + 1 = 6  
4. Clamp results (none are negative).  

## Cautions
- Assumes delta vector is correctly mapped from comparison case.  
- Zero-clamping must be applied uniformly across all tanks.  
- Conflicting rules in other trajectories (e.g., H20) are unresolved and may require further evidence.  

Current observations and environment feedback always override this skill.