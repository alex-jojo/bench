---
name: state-prediction-tk02-h19
description: |
  Skill: Valve Behavior Patterns from Trajectory H19
---

### Skill: Valve Behavior Patterns from Trajectory H19

**Established Rules:**

1. **V1 (A vs B):**
   - **EQUAL (A = B):**  
     - A increases by +1, B unchanged, D decreases by -1.  
     *(Observed in steps 1 and 6 of H19.)*
   - **LOW (A < B):**  
     - A increases by +1, B unchanged, D remains 0.  
     *(Observed in step 5 of H19.)*  
   - **HIGH (A > B):** Untested in this trajectory.

2. **V2 (B vs C):**
   - **LOW (B < C):**  
     - B increases by +1, C unchanged, D increases by +1.  
     *(Observed in step 2 of H19.)*  
   - **EQUAL (B = C):** Untested.  
   - **HIGH (B > C):** Untested.

3. **V3 (C vs D):**
   - **HIGH (C > D):**  
     - C increases by +1, D unchanged.  
     *(Observed in steps 3, 4, and 7 of H19.)*  
   - **EQUAL (C = D):** Untested.  
   - **LOW (C < D):** Untested.

**Unresolved Cases:**  
- No evidence in H19 for V1's HIGH (A > B), V2's EQUAL or HIGH, or V3's EQUAL/LOW scenarios.  
- Budget exhaustion (7 steps) in H19 did not reach the goal [6,6,10,5], indicating potential inefficiency in valve sequencing or untested rules.  

**Applicability:**  
- Apply established rules strictly for the tested comparison states.  
- Avoid assumptions about untested cases (e.g., V1 HIGH, V2 EQUAL/HIGH, V3 EQUAL/LOW).  

**Cited Trajectory:** H19.
