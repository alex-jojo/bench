# Valve Effect Inference Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve (V3) based on the comparison state (LOW) between its assigned tanks (C and D).

## Possible Strategies
1. Identify the valve (V3) and its assigned tanks (C and D).  
2. Determine the comparison state (LOW) between C and D.  
3. Apply the valve's fixed four-tank change: C decreases by 1, D increases by 1.  
4. Clamp negative values to zero.  

## Retrieved Lessons
- **V3 (C-D) in LOW (C < D):** C decreases by 1, D increases by 1 (state-prediction-tk08-h04, state-prediction-tk08-h20).  
- **Simultaneous changes:** All tank modifications occur at once, with negative values clamped to zero (valve-effect-inference-abstract).  

## Execution Checklist
- **Check valve:** Confirm the active valve is V3.  
- **Check comparison:** Verify C < D (LOW).  
- **Apply effect:**  
  - C = 3 - 1 = 2  
  - D = 7 + 1 = 8  
  - A and B remain unchanged (5 and 3).  
- **Clamp values:** Ensure all levels are non-negative (no clamping needed here).  

## Cautions
- Assumes the comparison state directly determines the valve's effect.  
- Delta values are based on pre-defined rules (e.g., V3 in LOW → C-1, D+1).  
- Other valves (V1/V2) have different rules and are not applicable here.  
- Current observations and environment feedback always override this skill.