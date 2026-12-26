---
name: state-prediction-tk03-h14
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
- **V3 (C-D):**  
  - If **C = D (EQUAL)**, then **A-1, B0, C-1, D0** (e.g., Step 2, 6 of H14).  
  - If **C < D (LOW)**, then **B+1, C+1, A0, D0** (e.g., Step 5 of H14).  

- **V2 (B-C):**  
  - If **B > C (HIGH)**, then **D+1, A0, B0, C0** (e.g., Step 1, 7 of H14).  

- **V1 (A-B):**  
  - If **A < B (LOW)**, then **B+1, D-1, A0, C0** (e.g., Step 3 of H14).  

**Applicability:**  
These rules apply to the specific comparison states observed in trajectory H14. For example, V3’s EQUAL and LOW cases are confirmed, but **V3’s HIGH case (C > D)** and other valve-comparison states (e.g., V1’s EQUAL/HIGH, V2’s EQUAL/LOW) remain untested.  

**Unresolved Cases:**  
- No evidence exists for V1 when **A = B** or **A > B**.  
- No evidence for V2 when **B = C** or **B < C**.  
- No evidence for V3 when **C > D**.  

**Conclusion:**  
The trajectory confirms specific valve behaviors for observed comparisons but does not rule out alternative effects for untested scenarios. Future actions should account for these limitations.  

**Trajectory Evidence:**  
- H14 Steps 1, 2, 3, 5, 6, 7 (observed changes).
