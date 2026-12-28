---
name: state-prediction-tk12-h03
description: |
  The skill identifies the following rules based on the observed trajectory:
---

The skill identifies the following rules based on the observed trajectory:

**Supported Rules:**
- **V1 (A, B):**  
  - **HIGH (A > B):** Delta [−1, 0, +1, −1]  
    (e.g., step 3: A=11→10, B=7→7, C=4→5, D=6→5).  
- **V2 (B, C):**  
  - **HIGH (B > C):** Delta [1, −1, 0, −1]  
    (e.g., step 2: B=8→7, C=4→4, D=7→6).  
- **V3 (C, D):**  
  - **LOW (C < D):** Delta [1, 1, −1, 0]  
    (e.g., step 1: C=5→4, D=7→7).  
  - **EQUAL (C = D):** Delta [0, 0, 0, 0]  
    (e.g., step 5: C=4→4, D=4→4).  

**Unresolved Cases:**  
- **V1 (A, B):**  
  - **EQUAL (A = B)** and **LOW (A < B)**: No observed data.  
- **V2 (B, C):**  
  - **EQUAL (B = C)** and **LOW (B < C)**: No observed data.  
- **V3 (C, D):**  
  - **HIGH (C > D)**: No observed data.  

**Key Observations:**  
- The delta for **V2 HIGH** consistently increases A by 1, decreases B by 1, and reduces D by 1.  
- **V3 LOW** increases A and B by 1, decreases C by 1, and leaves D unchanged.  
- **V3 EQUAL** has no effect on any tank.  

**Unverified Possibilities:**  
- The rules for **V1 EQUAL**, **V1 LOW**, **V2 EQUAL**, **V2 LOW**, and **V3 HIGH** remain untested. These cases could involve different delta vectors, but the trajectory does not provide evidence.  

This skill reflects the observed patterns and highlights the need for further data to validate untested scenarios.
