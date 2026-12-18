---
name: state-prediction-tk07-h14
description: |
  Skill for applying valve actions with delta vectors based on comparison cases
---

### Skill: Valve Action Rules and Observations

**Supported Rules:**  
- **V2 (B and C):**  
  - **LOW (B < C):** Delta = `[-1, +1, -1, 0]`  
  - **EQUAL (B == C):** Delta = `[-1, 0, 0, +1]`  

- **V3 (C and D):**  
  - **LOW (C < D):** Delta = `[0, 0, 0, 0]`  

**Unresolved Cases:**  
- **V2 HIGH (B > C):** No observed examples.  
- **V3 EQUAL (C == D) or HIGH (C > D):** No data to determine deltas.  

**Evidence from Trajectory H14:**  
- Delta vectors for V2's LOW and EQUAL cases are consistent.  
- V3's LOW case shows no change, but this may be an anomaly.  
- The trajectory ends with a reward of 0 (goal not met), but individual steps follow the derived rules.  

**Workflow:**  
1. [reuse skill: valve-delta-application | when: valve action specified | provides: delta vector application]  
2. Use predefined delta vectors for V2 and V3 based on comparison cases (HIGH/EQUAL/LOW).  
3. Apply deltas to all four tanks simultaneously, clamping to zero for negative values.  

**Verification:**  
- Confirm delta vectors match predefined rules for V2 and V3.  
- Ensure negative values are clamped to zero.  
- Validate that comparison cases correctly identify valve behavior.  

**Constraints / Guardrails:**  
- Only use delta vectors explicitly defined for V2 and V3.  
- Reuse the shared delta application method for consistency.  
- No partial or delayed application of deltas.  

**Output:**  
- Updated water levels of tanks A, B, C, D in [A, B, C, D] order after applying the delta vector.
