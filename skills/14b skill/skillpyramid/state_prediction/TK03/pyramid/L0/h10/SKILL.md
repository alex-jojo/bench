---
name: state-prediction-tk03-h10
description: |
  Skill: V2 Behavior in EQUAL and HIGH Cases
---

### Skill: V2 Behavior in EQUAL and HIGH Cases

**Observed Rules:**
- **When V2 is opened and B = C (EQUAL):**  
  - A decreases by 1.  
  - B remains unchanged.  
  - C decreases by 1.  
  - D remains unchanged.  
  *(Supported by H10 step 1: [2,3,3,7] → [1,3,2,7])*  

- **When V2 is opened and B > C (HIGH):**  
  - A remains unchanged.  
  - B remains unchanged.  
  - C remains unchanged.  
  - D increases by 1.  
  *(Supported by H10 steps 2–4: [1,3,2,7] → [1,3,2,10] via four increments of D)*  

**Unresolved Cases:**  
- The **LOW case (B < C)** for V2 is untested in this trajectory. No evidence rules it out.  

**Applicability:**  
- These rules apply to V2 actions where B and C are compared.  
- The observed changes align with the trajectory's outcome (goal achieved with budget).  

**Caveat:**  
- A single trajectory cannot confirm or refute rules for unobserved cases (e.g., V2 in LOW). Alternative explanations for untested scenarios remain possible.
