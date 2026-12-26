# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve (V1/V2/V3) based on comparisons between its assigned tanks, applying fixed rules for each comparison outcome.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).  
2. Compare the two tanks' levels before the valve opens (HIGH, EQUAL, or LOW).  
3. Apply the valve's predefined rules for the comparison type:  
   - **V1 (A/B):**  
     - HIGH (A > B): A increases by +1, B remains unchanged.  
     - EQUAL (A == B): Both A and B increase by +1.  
     - LOW (A < B): B increases by +1, A remains unchanged.  
   - **V2 (B/C):**  
     - HIGH (B > C): C increases by +1, B remains unchanged.  
     - EQUAL (B == C): Both B and C increase by +1.  
     - LOW (B < C): B increases by +1, C remains unchanged.  
   - **V3 (C/D):**  
     - HIGH (C > D): D increases by +1, C remains unchanged.  
     - EQUAL (C == D): C decreases by -1, D remains unchanged.  
     - LOW (C < D): C increases by +1, D remains unchanged.  
4. Update all affected tanks simultaneously, clamping values to ≥0.  

## Retrieved Lessons
- **V1 EQUAL rule**: Both A and B increase by +1 (confirmed in trajectory steps).  
- **Valve isolation**: Only the specified valve affects its assigned tanks; others remain inactive.  
- **Clamping**: If any tank's level drops below zero, set it to zero.  

## Execution Checklist
- **Step 1**: Confirm the active valve (V1 in this case).  
- **Step 2**: Compare the valve's assigned tanks (A and B).  
- **Step 3**: Apply the valve's rule for the comparison outcome (EQUAL → A+1, B+1).  
- **Step 4**: Update all tanks simultaneously.  
- **Step 5**: Clamp values to ≥0 if necessary.  

## Cautions
- **Rule conflicts**: Some rules (e.g., V3 LOW) show inconsistencies in trajectories; verify with environment feedback.  
- **Unverified cases**: For V2 HIGH or V3 HIGH, changes may not align with valve assignments.  
- **Budget constraints**: If the task requires multiple valve openings, ensure no budget overflow.  

Current observations and environment feedback always override this skill.