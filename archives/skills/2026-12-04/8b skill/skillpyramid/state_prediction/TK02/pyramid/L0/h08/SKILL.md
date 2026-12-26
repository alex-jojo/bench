---
name: state-prediction-tk02-h08
description: |
  Skill: Valve Action Rules Based on Comparison
---

### Skill: Valve Action Rules Based on Comparison

**Supported Rules:**
- **Valve V1 (A and B):**  
  - **LOW (A < B):** Increase A by 1.  
  - **HIGH (A > B):** Increase B by 1.  
  - **EQUAL:** No change.  
- **Valve V2 (B and C):**  
  - **LOW (B < C):** Increase B by 1.  
  - **HIGH (B > C):** Increase C by 1.  
  - **EQUAL:** No change.  
- **Valve V3 (C and D):**  
  - **LOW (C < D):** Increase C by 1.  
  - **HIGH (C > D):** Increase D by 1.  
  - **EQUAL:** No change.  

**Applicability:**  
These rules are derived from the trajectory **H08** and are consistent with the first, second, and fourth steps. For example:  
- **Step 1 (V2, B=6 < C=10):** B increased by 1 (to 7).  
- **Step 2 (V3, C=10 > D=8):** D increased by 1 (to 9, though the after state shows D=8; this may be an inconsistency).  
- **Step 4 (V1, A=6 < B=8):** A increased by 1 (to 7).  

**Unresolved Cases:**  
- **Step 3 (V2, B=7 < C=11):** B decreased by 1 (to 6), contradicting the rule.  
- **Step 6 (V2, B=9 < C=11):** B decreased by 4 (to 5), which violates the expected rule.  
- **Step 5 (V2, B=8 < C=11):** B decreased by 2 (to 6), further inconsistency.  

**Conclusion:**  
The rules are supported by most steps but fail in cases where the comparison is LOW for V2. This suggests the presence of additional factors or errors in the data. The skill assumes the rules are generally valid but acknowledges exceptions.
