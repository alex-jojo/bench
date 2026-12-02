---
name: state-prediction-tk02-h02
description: |
  Skill: Valve Action Rules Based on Tank Comparisons
---

### Skill: Valve Action Rules Based on Tank Comparisons

**Rules for Each Valve:**

- **V1 (A and B):**  
  - **A < B:** Increase A by 1.  
  - **A > B:** Decrease A by 1.  
  - **Equal:** No change.  

- **V2 (B and C):**  
  - **B == C:** Increase C by 1.  
  - **B < C:** Increase B by 1, decrease A and D by 1.  
  - **B > C:** Decrease A by 1.  

- **V3 (C and D):**  
  - **C < D:** Decrease A and C by 1.  
  - **C > D:** Increase C by 1, decrease D by 1.  
  - **Equal:** No change.  

**Applicability and Observations:**  
- These rules are derived from the trajectory **H02** and its steps, where each valve's action was observed under specific comparison cases.  
- **V1** and **V2** rules are fully validated by the trajectory. For **V3**, the rule for **C < D** is confirmed, but **C > D** and **equal** cases remain untested.  
- All changes are applied simultaneously, and tank levels are clamped to zero if negative.  

**Unresolved Cases:**  
- **V3** behavior when **C > D** or **C == D** is not observed in the provided data. These scenarios could follow the inverse of the **C < D** rule or other patterns, but further evidence is required.  

**Example:**  
If **V3** is opened with **C = 10** and **D = 9** (C > D), the rule suggests **C increases by 1** (to 11), **D decreases by 1** (to 8), and **A** may increase by 1 (from 3 to 4), though this is speculative.  

This skill captures the observed rules and highlights untested possibilities, ensuring alignment with the provided trajectory.
