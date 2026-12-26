# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on comparisons between its assigned tanks, applying fixed rules for each comparison type.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).  
2. Evaluate the comparison between the valve's two tanks (HIGH, EQUAL, LOW).  
3. Apply the valve's predefined rules for the comparison type to adjust the relevant tanks.  
4. Clamp tank levels to ≥0 after adjustments.  

## Retrieved Lessons
- **V1 (A, B)**:  
  - **LOW (A < B)**: B increases by +1, A remains unchanged.  
- **V2 (B, C)**:  
  - **LOW (B < C)**: B increases by +1, C remains unchanged.  
- **V3 (C, D)**:  
  - **LOW (C < D)**: C increases by +1, D remains unchanged.  

## Execution Checklist
- **Step 1**: Confirm the active valve (V1 in this case).  
- **Step 2**: Compare the valve's assigned tanks (A and B).  
  - A = 4, B = 10 → A < B → **LOW**.  
- **Step 3**: Apply V1's LOW rule:  
  - B increases by +1 → B = 10 + 1 = 11.  
  - A remains unchanged → A = 4.  
- **Step 4**: Other tanks (C and D) are unaffected.  
- **Step 5**: Final levels: [4, 11, 1, 4].  

## Cautions
- Assumes fixed valve effects per comparison; exact changes depend on pre-defined rules.  
- Unverified cases (e.g., V2 HIGH, V3 HIGH) may require further data.  
- Tank levels cannot drop below zero.  
- Current observations and environment feedback always override this skill.