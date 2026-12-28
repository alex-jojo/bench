---
name: state-prediction-tk06-h06
description: |
  The skill derived from the trajectory identifies the following rules:
---

The skill derived from the trajectory identifies the following rules:  
- **V1 (A/B):**  
  - **EQUAL (A=B):** Delta `[0, -1, -1, 0]` (A: 0, B: -1, C: -1, D: 0).  
  - **HIGH (A > B):** Delta `[+1, 0, -1, +1]` (A: +1, B: 0, C: -1, D: +1).  
- **V2 (B/C):**  
  - **HIGH (B > C):** Delta `[0, 0, +1, -1]` (B: 0, C: +1, D: -1).  
  - **EQUAL (B=C):** Delta `[+1, 0, 0, 0]` (A: +1, B: 0, C: 0, D: 0).  

**Unresolved cases:**  
- **V1's LOW (A < B)** and **V2's LOW (B < C)** are untested.  
- **V3 (C/D)** is never used in the trajectory, so its rules are unknown.  

The evidence confirms the delta vectors for V1 and V2 under specific comparison cases but leaves other scenarios unverified. Alternative explanations for untested cases remain possible.
