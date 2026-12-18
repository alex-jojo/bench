---
name: state-prediction-tk04-h07
description: |
  Skill: Valve Delta Rules and Unresolved Cases
---

### Skill: Valve Delta Rules and Unresolved Cases

**Supported Rules:**
1. **Valve V1 (A & B):**
   - **HIGH (A > B):** Delta = `[+1, 0, -1, +1]`  
     *Example: Trajectory H07, Step 3 (before [10,8,8,4] → after [11,8,7,5])*  
   - **EQUAL (A = B):** Unresolved (no data).  
   - **LOW (A < B):** Unresolved (no data).  

2. **Valve V2 (B & C):**
   - **HIGH (B > C):** Delta = `[+1, -1, +1, 0]`  
     *Example: Trajectory H07, Step 1 (before [9,8,6,4] → after [10,7,7,4])*  
   - **EQUAL (B = C):** Delta = `[0, +1, +1, 0]`  
     *Example: Trajectory H07, Step 2 (before [10,7,7,4] → after [10,8,8,4])*  
   - **LOW (B < C):** Unresolved (no data).  

3. **Valve V3 (C & D):**
   - **HIGH (C > D):** Delta = `[0, 0, 0, 0]`  
     *Example: Trajectory H07, Step 5 (before [12,6,8,6] → after [12,6,8,6])*  
   - **EQUAL (C = D):** Unresolved (no data).  
   - **LOW (C < D):** Unresolved (no data).  

**Unresolved Cases:**
- **V1 EQUAL/LOW:** No observed steps with V1 and comparison cases other than HIGH.  
- **V2 LOW:** No observed steps with V2 and B < C.  
- **V3 EQUAL/LOW:** No observed steps with V3 and C = D or C < D.  

**Observations:**
- Delta vectors may affect non-connected tanks (e.g., V2's HIGH case impacts A and D).  
- Some deltas (e.g., V3 HIGH) result in no change, suggesting a "no-op" rule.  
- The trajectory achieves the goal (reward=1) despite unresolved cases, indicating the observed rules suffice for success.  

**Note:** This skill applies only to the given trajectory and does not generalize to all possible scenarios.
