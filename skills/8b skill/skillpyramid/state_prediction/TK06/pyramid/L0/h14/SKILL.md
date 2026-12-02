---
name: state-prediction-tk06-h14
description: |
  Skill: Valve Effects Based on Comparison
---

### Skill: Valve Effects Based on Comparison

**Rules:**
- **V1 (A & B):**  
  - **LOW (A < B):** B decreases by 1.  
  - **HIGH (A > B):** A decreases by 1.  
  - **EQUAL:** No change.  

- **V2 (B & C):**  
  - **LOW (B < C):** C decreases by 1.  
  - **HIGH (B > C):** B decreases by 1.  
  - **EQUAL:** No change.  

- **V3 (C & D):**  
  - **LOW (C < D):** D decreases by 1.  
  - **HIGH (C > D):** D increases by 1.  
  - **EQUAL:** No change.  

**Applicability:**  
These rules are derived from observed changes in the trajectory. For example:  
- **V3** in steps 1 and 3 (LOW) caused **D** to decrease by 1.  
- **V2** in steps 2 and 4 (LOW) caused **C** to decrease by 1.  
- **V1** in step 7 (HIGH) caused **A** to increase by 1 (contradicting the rule, indicating possible exceptions or untested cases).  

**Unresolved Cases:**  
- **V1** in step 7 (A=10, B=6, HIGH) resulted in **A** increasing by 1, which conflicts with the rule (HIGH: A decreases by 1). This suggests either an untested scenario or a possible error in the trajectory data.  
- **V3** in step 5 (C=5, D=6, LOW) showed no change, contradicting the expected **D** decrease. This might indicate a special condition or data inconsistency.  

**Evidence:**  
- Trajectory **H14** confirms the rules for **V2** and **V3** in LOW cases.  
- **V1** rules are inferred from steps where **A** and **B** comparisons are clear.  

**Conclusion:**  
The rules apply to **V2** and **V3** in LOW cases, but **V1** and other scenarios (e.g., HIGH for **V3**) require further validation. The trajectory's inconsistency in step 7 highlights the need for additional data to refine the skill.
