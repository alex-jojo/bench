---
name: state-prediction-tk10-h18
description: |
  Skill: Valve Action Rules from Trajectory H18
---

### Skill: Valve Action Rules from Trajectory H18

**Supported Rules:**
- **V2 (B vs C = EQUAL):** Decreases B by 1, increases D by 1.  
  *Evidence:* Steps 1 and 6 of H18 (e.g., [3,6,6,3] → [3,5,6,4], [4,5,5,5] → [4,4,5,6]).
- **V1 (A vs B = LOW):** Decreases B by 1, increases D by 1.  
  *Evidence:* Steps 2 and 5 of H18 (e.g., [3,6,6,3] → [3,4,6,5], [4,6,5,4] → [4,5,5,5]).
- **V3 (C vs D = HIGH):** Increases B by 1, decreases C by 1.  
  *Evidence:* Step 3 of H18 ([3,4,6,5] → [3,5,5,5]).
- **V3 (C vs D = EQUAL):** Increases A and B by 1, decreases D by 1.  
  *Evidence:* Step 4 of H18 ([3,5,5,5] → [4,6,5,4]).

**Unresolved Cases:**
- **V1 (A vs B = HIGH or EQUAL):** No observations.
- **V2 (B vs C = HIGH or LOW):** No observations.
- **V3 (C vs D = LOW):** No observations.

**Conclusion:**  
The observed rules apply to the specific comparison cases in the trajectory. Other valve-comparison combinations remain untested and cannot be ruled out based on this evidence.
