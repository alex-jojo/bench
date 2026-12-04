---
name: state-prediction-tk05-h03
description: |
  **Skill:**
---

**Skill:**  
When a valve is opened and the left tank is **LOW** relative to the right, apply the following changes:  
- **V1 (A vs B):** A decreases by 1, C increases by 1 (B and D unchanged).  
- **V2 (B vs C):** A increases by 1, C increases by 1 (B and D unchanged).  
- **V3 (C vs D):** B decreases by 1, C and D increase by 1 (A unchanged).  

**Applicability:**  
This rule is supported by trajectory **H03**, where all valve operations occurred under the **LOW** comparison state. For example:  
- **V1** (A=6 vs B=7 → LOW): A decreased by 1, C increased by 1.  
- **V2** (B=6 vs C=8 → LOW): A increased by 1, C increased by 1.  
- **V3** (C=7 vs D=10 → LOW): B decreased by 1, C and D increased by 1.  

**Unresolved Cases:**  
The trajectory does not test **HIGH** or **EQUAL** comparisons for any valve. Thus, the effects of opening valves in those states remain untested and cannot be generalized from this data. For instance, opening **V1** when A is **HIGH** (A > B) or **EQUAL** (A = B) is not observed here.  

**Evidence:**  
- **H03** confirms the **LOW**-triggered changes for V1, V2, and V3.  
- No evidence rules out alternative behaviors for **HIGH** or **EQUAL** cases.
