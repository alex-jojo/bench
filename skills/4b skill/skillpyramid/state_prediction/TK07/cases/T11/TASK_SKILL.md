# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve (V1, V2, or V3) based on predefined delta vectors tied to valve assignments and comparison cases.

## Possible Strategies
1. **Identify Valve**: Extract the valve from the action parameter (e.g., "V1", "V2", "V3").  
2. **Determine Comparison Case**: Compare the two tanks controlled by the valve using the before state.  
   - For V1 (A/B): Compare A and B.  
   - For V2 (B/C): Compare B and C.  
   - For V3 (C/D): Compare C and D.  
   - Use "HIGH" if left > right, "EQUAL" if they match, "LOW" if left < right.  
3. **Retrieve Delta Vector**: Use the valve's rule table to get the delta vector for the comparison case.  
   - For V1 in LOW (A < B): Delta = `[0, -1, 0, 0]`  
   - For V2 in HIGH (B > C): Delta = `[0, 0, -1, 0]`  
   - For V3 in LOW (C < D): Delta = `[0, 0, 0, 0]`  
   - (Other cases require evidence from trajectories; use the most consistent rule.)  
4. **Apply Delta**: Update all four tanks simultaneously:  
   `next_state[i] = max(0, before[i] + delta[i])`  
5. **Clamp to Zero**: Ensure no tank level drops below zero.  

## Retrieved Lessons
- **V1 in LOW (A < B)**: Delta `[0, -1, 0, 0]` (confirmed in trajectories H15, H16).  
- **V2 in HIGH (B > C)**: Delta `[0, 0, -1, 0]` (confirmed in H15, H16).  
- **V3 in LOW (C < D)**: Delta `[0, 0, 0, 0]` (confirmed in H15, H16).  
- Delta vectors apply to all four tanks even if the valve is assigned to only two.  

## Execution Checklist
- **Step 1**: Valve is "V1" (from action parameter).  
- **Step 2**: Compare A (5) and B (8): A < B → comparison_case = "LOW".  
- **Step 3**: Use V1's rule for LOW: Delta = `[0, -1, 0, 0]`.  
- **Step 4**: Apply delta:  
  A: 5 + 0 = 5  
  B: 8 + (-1) = 7  
  C: 9 + 0 = 9  
  D: 2 + 0 = 2  
- **Step 5**: All values are non-negative → no clamping needed.  

## Cautions
- Use only delta vectors confirmed by trajectories (e.g., V1 in LOW, V2 in HIGH, V3 in LOW).  
- Unresolved cases (e.g., V1 in HIGH, V2 in EQUAL) require further evidence.  
- Delta vectors may include changes to unassigned tanks (e.g., V3 affects B in some cases).  
- Current observations and environment feedback always override this skill.