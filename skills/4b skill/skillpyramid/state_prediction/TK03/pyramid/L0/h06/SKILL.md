---
name: state-prediction-tk03-h06
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes the following rules for valve actions based on comparison cases:  

1. **V2 (B & C):**  
   - **Comparison: LOW (B < C)** → Delta: `[ -1, +1, 0, 0 ]` (B decreases by 1, C increases by 1).  
   *Tested in step 1 (before: [10,6,9,10] → after: [9,5,10,10]).*  

2. **V3 (C & D):**  
   - **Comparison: EQUAL (C = D)** → Delta: `[ 0, 0, -1, 0 ]` (C decreases by 1, D remains).  
   *Tested in steps 2 and 5 (before: [9,5,10,10] → after: [8,5,9,10]; before: [7,6,10,10] → after: [7,6,9,10]).*  
   - **Comparison: LOW (C < D)** → Delta: `[ 0, 0, +1, 0 ]` (C increases by 1, D remains).  
   *Tested in step 3 (before: [8,5,9,10] → after: [7,6,10,10]).*  

3. **V1 (A & B):**  
   - **Comparison: HIGH (A > B)** → Delta: `[ +1, 0, 0, 0 ]` (A increases by 1, B remains).  
   *Tested in step 4 (before: [7,6,10,10] → after: [8,6,10,10]).*  

**Unverified Cases:**  
- **V2 (B & C):** Rules for **HIGH (B > C)** or **EQUAL (B = C)** are untested.  
- **V1 (A & B):** Rules for **EQUAL (A = B)** or **LOW (A < B)** are untested.  
- **V3 (C & D):** Rule for **HIGH (C > D)** is untested.  

**Conclusion:**  
The trajectory confirms specific delta vectors for V2 (LOW), V3 (EQUAL, LOW), and V1 (HIGH). Other comparison cases for these valves remain untested and cannot be generalized. The observed rules apply only to the tested scenarios.
