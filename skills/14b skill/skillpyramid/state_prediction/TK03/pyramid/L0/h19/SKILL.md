---
name: state-prediction-tk03-h19
description: |
  Skill: Valve-Driven Water Level Adjustment
---

### Skill: Valve-Driven Water Level Adjustment

**Observed Rules:**
- **V1 (A & B):**  
  - If **A < B (LOW)**: Increase B by 1, decrease D by 1.  
  - *Untested:* A > B (HIGH) or A = B (EQUAL).  

- **V2 (B & C):**  
  - If **B = C (EQUAL)**: Decrease A and C by 1.  
  - If **B > C (HIGH)**: Increase D by 1.  
  - *Untested:* B < C (LOW).  

- **V3 (C & D):**  
  - If **C = D (EQUAL)**: Decrease A and C by 1.  
  - If **C < D (LOW)**: Decrease A by 1, increase B and C by 1.  
  - *Untested:* C > D (HIGH).  

**Applicability:**  
Apply the above changes based on the comparison of the assigned tanks (left vs. right) **before** opening the valve. All changes occur **simultaneously**. If a level would drop below zero, set it to zero.  

**Unresolved Cases:**  
- No evidence for V2 (B < C) or V3 (C > D).  
- Trajectory H19 confirms the observed rules but does not test other scenarios.  

**Example from H19:**  
- Step 1: V2 (B=8, C=8 → EQUAL) → [A-1, C-1].  
- Step 5: V3 (C=6, D=9 → LOW) → [A-1, B+1, C+1].  
- Step 7: V1 (A=0, B=9 → LOW) → [B+1, D-1].  

**Note:** This skill is derived from the observed trajectory and does not generalize beyond the tested cases.
