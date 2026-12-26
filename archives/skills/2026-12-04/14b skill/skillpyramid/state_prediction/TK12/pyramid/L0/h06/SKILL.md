---
name: state-prediction-tk12-h06
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):** If A < B (LOW), decrease A by 1 and increase C by 1.  
  *(Observed in steps 1, 4, 5 of trajectory H06.)*  
- **V2 (B-C):** If B > C (HIGH), decrease B by 1, increase A by 1, and decrease D by 1.  
  *(Observed in step 2 of trajectory H06.)*  
- **V3 (C-D):** If C < D (LOW), increase A and B by 1, and decrease C by 1.  
  *(Observed in step 3 of trajectory H06.)*  

**Applicability:**  
These rules apply when the specified valve is opened and the assigned tanks match the observed comparison (LOW/HIGH). All changes occur simultaneously.  

**Unresolved Cases:**  
- V1's effects for **HIGH** (A > B) or **EQUAL** (A = B) are untested.  
- V2's effects for **LOW** (B < C) or **EQUAL** (B = C) are untested.  
- V3's effects for **HIGH** (C > D) or **EQUAL** (C = D) are untested.  

**Evidence:**  
- Trajectory **H06** confirms the rules for the observed comparison cases.  
- No evidence rules out alternative explanations for untested scenarios.
