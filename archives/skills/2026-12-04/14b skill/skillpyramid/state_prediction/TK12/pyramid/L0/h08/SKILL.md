---
name: state-prediction-tk12-h08
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A vs B):**  
   - **HIGH (A > B):** Decrease A by 1, increase C by 1, decrease D by 1.  
     *(Observed in steps 1, 5)*  
   - **EQUAL (A = B):** Decrease A by 1.  
     *(Observed in step 7)*  

2. **V2 (B vs C):**  
   - **LOW (B < C):** Increase C by 1, decrease D by 1.  
     *(Observed in steps 2, 4)*  

3. **V3 (C vs D):**  
   - **HIGH (C > D):** Increase B by 1, decrease C by 1.  
     *(Observed in steps 3, 6)*  

**Unresolved Cases:**  
- **V1 (A < B):** No data; effect unknown.  
- **V2 (B > C or B = C):** No data; effect unknown.  
- **V3 (C < D or C = D):** No data; effect unknown.  

**Applicability:**  
The rules above apply strictly to the observed comparison states in trajectory **H08**. Other scenarios (e.g., V1 when A < B) remain untested and cannot be generalized from this data.  

**Evidence:**  
- Trajectory **H08** confirms the changes for the listed cases.  
- No contradictions in the observed transitions.
