---
name: state-prediction-tk01-h14
description: |
  Skill: Valve Action Rules and Comparison Cases
---

### Skill: Valve Action Rules and Comparison Cases  
**Applicability:**  
- **Valve V3 (C and D):**  
  - **Comparison Case LOW (C < D):**  
    - Δ = [0, 0, -1, +1]  
    - *Example:* Trajectory H14, Step 1: [9,10,7,10] → [8,10,6,11] (C: -1, D: +1).  
  - **Untested Cases:**  
    - HIGH or EQUAL for V3.  

- **Valve V2 (B and C):**  
  - **Comparison Case HIGH (B > C):**  
    - Δ = [0, +1, 0, +1]  
    - *Example:* Trajectory H14, Steps 2–7: B increases by 1, D increases by 1 (e.g., [8,10,6,11] → [8,11,6,12]).  
  - **Untested Cases:**  
    - LOW or EQUAL for V2.  

**Observations:**  
- **Confirmed Rules:**  
  - V3’s LOW case reliably reduces C and increases D.  
  - V2’s HIGH case increases B and D (contradicts initial valve assignment to B and C).  
- **Unresolved:**  
  - V2’s effect on D violates the stated valve assignments. Possible errors in problem setup or unobserved rules.  
  - No evidence for V2’s LOW/EQUAL cases or V3’s HIGH/EQUAL cases.  

**Caveats:**  
- The observed V2 behavior (affecting D) contradicts the stated valve assignments. This may indicate a typo in the problem or unaccounted interactions.  
- The skill assumes the given steps are correct and derives rules from them, even if they conflict with the initial context.
