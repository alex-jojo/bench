---
name: state-prediction-tk08-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
The observations establish the following rules for valve effects based on tank comparisons:  

- **V1 (A and B):**  
  - **HIGH (A > B):** B increases by 1, A remains unchanged.  
  - **EQUAL (A = B):** A increases by 1, B decreases by 1.  
  - **LOW (A < B):** A increases by 1, B remains unchanged.  

- **V2 (B and C):**  
  - **HIGH (B > C):** B increases by 1, C decreases by 1.  
  - **EQUAL (B = C) and LOW (B < C):** Effects untested.  

- **V3 (C and D):**  
  - **LOW (C < D):** C decreases by 1, D increases by 1.  
  - **HIGH (C > D) and EQUAL (C = D):** Effects untested.  

**Unverified Cases:**  
- For **V2**, the EQUAL and LOW comparisons (B = C or B < C) are untested.  
- For **V3**, the HIGH and EQUAL comparisons (C > D or C = D) are untested.  

**Trajectory ID:** H05  
**Supported Rules:** Confirmed for V1 (HIGH, EQUAL, LOW) and V2 (HIGH) in the given steps.  
**Unresolved Cases:** Remaining comparisons for V2 and V3 require further data to validate.
