---
name: state-prediction-tk06-h18
description: |
  Skill: Valve Effect Rules for Tank Level Adjustments
---

### Skill: Valve Effect Rules for Tank Level Adjustments

**Rules:**
- **V1 (A and B):**  
  - If **A < B**, **A decreases by 1**.  
  - If **A > B**, **A increases by 1**.  
  - If **A = B**, no change.  
- **V2 (B and C):**  
  - If **B > C**, **C increases by 1**.  
  - If **B < C**, **C decreases by 1**.  
  - If **B = C**, no change.  
- **V3 (C and D):**  
  - If **C < D**, **D decreases by 1**.  
  - If **C > D**, **D increases by 1**.  
  - If **C = D**, no change.  

**Applicability:**  
These rules were derived from the trajectory **H18**, where all steps align with the observed changes. For example:  
- **V3** opened when **C < D** (step 1: C=2, D=6 → D decreases by 1).  
- **V2** opened when **B > C** (step 2: B=9, C=2 → C increases by 1).  
- **V1** opened when **A < B** (step 4: A=5, B=10 → A decreases by 1).  

**Unresolved Cases:**  
- **Edge Cases:** If a tank's level drops below zero after adjustment, it is set to zero (e.g., if D=1 and C=2, opening V3 would reduce D to 0).  
- **Equal Levels:** The rules specify no change, but if a valve is opened when levels are equal, the outcome depends on the valve's internal logic (not tested in this trajectory).  

**Evidence:**  
Trajectory **H18** confirms the rules for all steps. No contradictions were found. Future tasks must account for edge cases where tank levels might be zero or where equal comparisons occur.
