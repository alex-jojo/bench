# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve (V1: A/B, V2: B/C, V3: C/D) based on comparison cases between assigned tanks.

## Possible Strategies
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D).  
2. **Determine Comparison Case**: Compare the assigned tanks (EQUAL, HIGH, LOW).  
3. **Apply Delta Vector**: Use state-prediction-tk11-h07 to retrieve the delta vector for the valve and comparison case.  
4. **Update Tanks**: Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.  

## Retrieved Lessons
- **V3 (C/D) - LOW (C < D)**: Delta vector `[0, 0, 0, 0]` (from state-prediction-tk11-h07).  
- **Valve Assignment**: V3 affects tanks C and D only.  
- **Clamping Rule**: All updates must clamp to zero if negative.  

## Execution Checklist
- **Step 1**: Confirm valve is V3.  
- **Step 2**: Compare C (4) and D (9) → "LOW" (C < D).  
- **Step 3**: Retrieve delta vector for V3 LOW → `[0, 0, 0, 0]`.  
- **Step 4**: Apply delta to all tanks:  
  - A: 4 + 0 = 4  
  - B: 10 + 0 = 10  
  - C: 4 + 0 = 4  
  - D: 9 + 0 = 9  
- **Step 5**: Clamp all values to zero or higher (no changes needed).  

## Cautions
- Delta vectors for untested cases (e.g., V2 EQUAL, V3 HIGH) are not specified and require further evidence.  
- Always verify that delta vectors align with valve assignments (e.g., V3 only affects C/D).  
- If the environment provides conflicting rules, prioritize the most specific trajectory evidence (e.g., state-prediction-tk11-h07).  

Current observations and environment feedback always override this skill.