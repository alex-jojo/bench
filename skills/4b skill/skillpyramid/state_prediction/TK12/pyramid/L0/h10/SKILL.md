---
name: state-prediction-tk12-h10
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory H10, the following rules are supported:  

1. **Valve V1 (HIGH):** When comparing tanks A (8) and B (4), the delta is **[-1, 0, +1, -1]** (A-1, B-0, C+1, D-1).  
2. **Valve V2 (HIGH):** When comparing tanks B (5) and C (2), the delta is **[+1, -1, 0, -1]** (A+1, B-1, C-0, D-1).  
3. **Valve V3 (LOW):** When comparing tanks C (3) and D (9), the delta is **[+1, +1, -1, 0]** (A+1, B+1, C-1, D-0).  

**Unverified Cases:**  
- Other comparison cases for V1 (EQUAL, LOW), V2 (LOW), and V3 (HIGH, EQUAL) are not tested in this trajectory.  
- The rules apply only to the observed scenarios (HIGH for V1/V2, LOW for V3).  

**Evidence:**  
- Step 1 (V1-HIGH): [8,4,2,10] → [7,4,3,9].  
- Step 2 (V3-LOW): [7,4,3,9] → [8,5,2,9].  
- Step 3 (V2-HIGH): [8,5,2,9] → [9,4,2,8].  
- Step 4 (V3-LOW): [9,4,2,8] → [10,5,1,8].  

**Notes:**  
- The delta vectors are applied simultaneously to all four tanks, even though valves control only two tanks.  
- No contradictions in the trajectory, confirming consistency of the derived rules.
