---
name: state-prediction-tk06-h08
description: |
  Skill: Valve Operation Based on Tank Comparison States
---

### Skill: Valve Operation Based on Tank Comparison States

**Observed Rules from Trajectory H08:**

1. **V1 (A & B):**  
   - **HIGH (A > B):**  
     - A increases by 1, B unchanged, C decreases by 1, D increases by 1.  
     - *Evidence:* Steps 3, 6, 7 (e.g., [6,2,2,8] → [7,2,1,9]).  

2. **V2 (B & C):**  
   - **LOW (B < C):**  
     - A increases by 1, B unchanged, C decreases by 1, D decreases by 1.  
     - *Evidence:* Step 1 ([4,2,3,9] → [5,2,2,8]).  
   - **EQUAL (B = C):**  
     - A increases by 1, others unchanged.  
     - *Evidence:* Step 2 ([5,2,2,8] → [6,2,2,8]).  
   - **HIGH (B > C):**  
     - C increases by 1, D decreases by 1; A and B unchanged.  
     - *Evidence:* Step 4 ([7,2,1,9] → [7,2,2,8]).  

3. **V3 (C & D):**  
   - **LOW (C < D):**  
     - B increases by 1, D decreases by 1; A and C unchanged.  
     - *Evidence:* Step 5 ([7,2,2,8] → [7,3,2,7]).  

**Unresolved Cases:**  
- V1's **EQUAL** (A = B) and **LOW** (A < B) scenarios are untested.  
- V3's **EQUAL** (C = D) and **HIGH** (C > D) scenarios are untested.  
- V2's **HIGH** (B > C) was tested but not in all possible contexts (e.g., different initial levels).  

**Applicability:**  
Use the observed rules for the tested comparison states. For untested cases, avoid assumptions; further trials are needed.  

**Cited Trajectory:**  
- H08: Steps 1–7 confirm the above rules and highlight untested possibilities.
