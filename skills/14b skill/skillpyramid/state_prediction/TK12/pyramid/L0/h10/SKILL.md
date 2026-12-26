---
name: state-prediction-tk12-h10
description: |
  Skill: Valve Action Effects from Trajectory H10
---

### Skill: Valve Action Effects from Trajectory H10

**Supported Rules:**
- **V1 (A-B) HIGH (A > B):**  
  Apply delta `[-1, 0, +1, -1]` to tanks [A, B, C, D].  
  *Observed in step 1 of H10: [8,4,2,10] → [7,4,3,9].*

- **V2 (B-C) HIGH (B > C):**  
  Apply delta `[+1, -1, 0, -1]` to tanks [A, B, C, D].  
  *Observed in step 3 of H10: [8,5,2,9] → [9,4,2,8].*

- **V3 (C-D) LOW (C < D):**  
  Apply delta `[+1, +1, -1, 0]` to tanks [A, B, C, D].  
  *Observed in steps 2 and 4 of H10: [7,4,3,9] → [8,5,2,9] and [9,4,2,8] → [10,5,1,8].*

**Applicability:**  
These rules are confirmed by the trajectory H10. The observed changes align with the valve-comparison cases and their associated delta vectors.

**Unresolved Cases:**  
- No evidence for V1 (EQUAL/LOW), V2 (EQUAL/LOW), or V3 (HIGH/EQUAL).  
- Other scenarios (e.g., V2 in LOW) remain untested in this instance.

**Note:** A single example (H10) confirms these rules but does not rule out alternative explanations for untested cases.
