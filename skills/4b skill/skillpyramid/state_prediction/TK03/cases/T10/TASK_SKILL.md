# Valve V3 Low Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V3 with a LOW comparison between C and D, applying fixed delta rules from observed trajectory patterns.

## Possible Strategies
1. Confirm valve is V3 (assigned to C and D).  
2. Compare C and D tanks: C=5, D=8 → LOW.  
3. Retrieve delta vector for V3 and LOW case: `[-1, +1, +1, 0]`.  
4. Apply delta to all four tanks simultaneously:  
   - A: 0 + (-1) = -1 → 0  
   - B: 0 + 1 = 1  
   - C: 5 + 1 = 6  
   - D: 8 + 0 = 8  
5. Clamp negative values to zero.  

## Retrieved Lessons
- **Valve-delta-rules-based-on-comparison-cases**: Delta lookup for V3 LOW case.  
- **State-prediction-tk03-h11**: V3 LOW → `[-1, +1, +1, 0]`.  
- **State-prediction-tk03-h01**: V3 LOW → `[-1, +1, +1, 0]`.  

## Execution Checklist
- **Confirm valve**: Action is V3.  
- **Compare C and D**: 5 < 8 → LOW.  
- **Apply delta**: `[-1, +1, +1, 0]` to all tanks.  
- **Clamp negatives**: A becomes 0.  

## Cautions
- Ensure comparison is between correct tanks (C and D for V3).  
- Verify delta rules match observed trajectory patterns.  
- Negative values must be clamped to zero.  
- Trajectory data confirms consistency for V3 LOW case.