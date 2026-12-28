---
name: state-prediction-tk02-h11
description: |
  **Skill Output:**
---

**Skill Output:**

The trajectory H11 establishes the following rules for valve operations based on comparison cases:

1. **V3 (C & D):**  
   - **EQUAL (C = D):** Delta vector `[-1, -1, +1, 0]` (A/B decrease by 1, C increases by 1, D remains).  
   - **HIGH (C > D):** Delta vector `[0, 0, +1, 0]` (C increases by 1, others unchanged).  

2. **V1 (A & B):**  
   - **EQUAL (A = B):** Delta vector `[+1, 0, 0, -1]` (A increases by 1, D decreases by 1).  

3. **V2 (B & C):**  
   - **HIGH (B < C):** Delta vector `[0, +1, 0, +1]` (B increases by 1, D increases by 1).  

**Unresolved Cases:**  
- **V3 LOW (C < D):** No evidence.  
- **V1 HIGH/LOW (A > B or A < B):** No evidence.  
- **V2 LOW (B > C):** No evidence.  

**Applicability:**  
Rules are confirmed for the tested cases in the trajectory. Other cases remain untested and require further data. The delta vectors are applied simultaneously to all tanks, even if valves affect only two tanks.  

**Trajectory ID:** H11  
**Observations:**  
- V3's EQUAL case reduces A/B by 1 and increases C.  
- V1's EQUAL case increases A and decreases D.  
- V2's HIGH case increases B and D.  

**Note:** A single example (e.g., H11) cannot confirm universal rules. Untested scenarios (e.g., V3 LOW) may have alternative explanations.
