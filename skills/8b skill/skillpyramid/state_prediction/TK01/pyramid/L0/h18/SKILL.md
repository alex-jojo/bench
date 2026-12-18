---
name: state-prediction-tk01-h18
description: |
  Skill: Valve Delta Rules for Tank Level Adjustments
---

### Skill: Valve Delta Rules for Tank Level Adjustments

#### **Supported Rules**  
1. **Valve V1 (A and B):**  
   - **HIGH (A > B):**  
     - Delta: `[+1, 0, 0, 0]` (increase A by 1, B unchanged).  
     - *Evidence:* Trajectory H18, steps 5 and 6 (A=7→8, B=4→4).  

2. **Valve V2 (B and C):**  
   - **EQUAL (B = C):**  
     - Delta: `[0, 0, +1, 0]` (increase C by 1, B unchanged).  
     - *Evidence:* Trajectory H18, step 1 (B=6→6, C=6→7).  
   - **LOW (B < C):**  
     - Delta: `[0, -1, +1, 0]` (decrease B by 1, increase C by 1).  
     - *Evidence:* Trajectory H18, steps 3 and 4 (B=6→5, C=8→9).  
   - **HIGH (B > C):**  
     - Delta: `[0, +1, -1, 0]` (increase B by 1, decrease C by 1).  
     - *Unverified:* No observed case in H18.  

3. **Valve V3 (C and D):**  
   - **HIGH (C > D):**  
     - Delta: `[0, 0, +1, 0]` (increase C by 1, D unchanged).  
     - *Evidence:* Trajectory H18, step 2 (C=7→8, D=2→2).  
   - **LOW (C < D):**  
     - Delta: `[0, 0, -1, +1]` (decrease C by 1, increase D by 1).  
     - *Unverified:* No observed case in H18.  
   - **EQUAL (C = D):**  
     - Delta: `[0, 0, 0, 0]` (no change).  
     - *Unverified:* No observed case in H18.  

#### **Unresolved Cases**  
- **V1:** Rules for **EQUAL** (A = B) and **LOW** (A < B) are untested.  
- **V2:** Rule for **HIGH** (B > C) is untested.  
- **V3:** Rules for **EQUAL** (C = D) and **LOW** (C < D) are untested.  

#### **Key Observations**  
- The delta vector is applied to **all four tanks** but only affects the two connected by the valve (others remain unchanged).  
- The **comparison_case** is determined by the **before** state of the valve’s connected tanks.  
- The trajectory H18 demonstrates consistent deltas for observed cases but lacks evidence for others.  

#### **Applicability**  
This skill applies to **trajectories with the same valve assignments and comparison criteria**. Unverified rules may behave differently in other contexts.
