# Valve-V1-High-Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 with a HIGH comparison between tanks A and B.

## Possible Strategies
1. Identify that V1 affects tanks A and B.  
2. Compare A (10) and B (6) to determine the comparison result (HIGH).  
3. Apply V1's predefined effect for HIGH: increase A by +1, leave B unchanged.  
4. Clamp all tank levels to zero if they drop below zero.  
5. Update the tank levels accordingly.  

## Retrieved Lessons
- **Valve-driven-tank-state-prediction-framework**: Maps comparisons to valve effects (HIGH → +1 to higher tank).  
- **Valve-driven-tank-state-prediction**: Defines fixed changes for valve operations based on comparisons.  
- **State-prediction-tk01-h01**: Confirms V1's HIGH effect as +1 to A and 0 to B.  

## Execution Checklist
- **Check valve**: Confirm V1 is active (assigned to A and B).  
- **Compare tanks**: A (10) > B (6) → HIGH.  
- **Apply effect**: A → 10 + 1 = 11, B → 6.  
- **Clamp values**: All tanks remain ≥ 0.  
- **Output result**: [11, 6, 4, 8].  

## Cautions
- Assumes the HIGH comparison directly maps to the predefined V1 effect.  
- If valve behavior varies (e.g., untested cases), adjust logic based on new evidence.  
- Current observations and environment feedback always override this skill.