---
name: state-prediction-tk06-h11
description: |
  Skill: Valve Action Rules from Trajectory H11
---

### Skill: Valve Action Rules from Trajectory H11

**Observed Rules:**
1. **V2 (B-C Valve):**  
   - **Case:** B > C (HIGH)  
   - **Delta:** `[0, 0, +1, -1]`  
   - **Evidence:** Step 1: `[8,7,4,2]` → `[8,7,5,1]` (C↑1, D↓1).

2. **V3 (C-D Valve):**  
   - **Case:** C > D (HIGH)  
   - **Delta:** `[0, +1, -1, +1]`  
   - **Evidence:** Step 2: `[8,7,5,1]` → `[8,8,4,2]` (B↑1, C↓1, D↑1).

3. **V1 (A-B Valve):**  
   - **Case 1:** A = B (EQUAL)  
     - **Delta:** `[0, -1, -1, 0]`  
     - **Evidence:** Step 3: `[8,8,4,2]` → `[8,7,3,2]` (B↓1, C↓1).  
   - **Case 2:** A > B (HIGH)  
     - **Delta:** `[+1, 0, -1, +1]`  
     - **Evidence:** Step 4: `[8,7,3,2]` → `[9,7,2,3]` (A↑1, C↓1, D↑1).

**Unresolved Cases:**  
- **V1 (LOW case: A < B):** Not tested in this trajectory.  
- **V2 (EQUAL/LOW cases):** Not tested.  
- **V3 (EQUAL/LOW cases):** Not tested.  

**Conclusion:** The observed rules align with the trajectory steps. However, untested cases (e.g., V1 in LOW) remain speculative. Use the confirmed deltas for the tested comparison cases.  

**Trajectory ID:** H11
