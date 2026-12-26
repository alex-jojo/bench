---
name: state-prediction-tk02-h02
description: |
  **Skill Output:**
---

**Skill Output:**  
The observed effects for the valves are:  

- **V2**:  
  - **EQUAL** (B = C): +1 to C, 0 to B.  
  - **LOW** (B < C): +1 to B, 0 to C.  
  - **HIGH** (B > C): 0 to B and C.  

- **V3**:  
  - **LOW** (C < D): -1 to C, 0 to D.  

- **V1**:  
  - **LOW** (A < B): +1 to A, 0 to B.  

**Unverified Cases**:  
- **V1**: When A > B (HIGH) or A = B (EQUAL), the effect is untested.  
- **V3**: When C = D (EQUAL) or C > D (HIGH), the effect is untested.  
- **V2**: When the comparison is HIGH (B > C), the effect is confirmed as 0 to both tanks, but other scenarios (e.g., EQUAL, LOW) are already observed.  

**Key Evidence**:  
- **V2**’s behavior is fully determined for all three comparisons based on trajectory steps (e.g., EQUAL → +1 to C; LOW → +1 to B; HIGH → 0 to both).  
- **V3**’s effect for LOW is confirmed (C-1, D-0).  
- **V1**’s effect for LOW is confirmed (+1 to A, 0 to B).  

**Resolutions**:  
- The trajectory confirms specific valve effects for certain comparisons but leaves others unexplored.  
- All changes are applied simultaneously, and tank levels are clamped to ≥0.  

**Trajectory IDs**:  
- **H02**: Steps 1–6 confirm the above rules.  
- **Unverified**: No steps test V1’s HIGH/EQUAL or V3’s HIGH/EQUAL.
