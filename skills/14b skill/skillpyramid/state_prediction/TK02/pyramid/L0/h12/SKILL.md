---
name: state-prediction-tk02-h12
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Supported Rules:**
- **V1 (A & B) when HIGH (A > B):**  
  A decreases by 1, C decreases by 1, D increases by 1 (observed in H12 step 1: [5,3,6,7] → [4,3,5,8]).  
- **V1 (A & B) when LOW (A < B):**  
  A increases by 1 (observed in H12 step 5: [2,3,4,7] → [3,3,4,7]).  
- **V3 (C & D) when LOW (C < D):**  
  A decreases by 1, C decreases by 1 (observed in H12 steps 2–3: [4,3,5,8] → [3,3,4,8] → [2,3,3,8]).  
- **V2 (B & C) when EQUAL (B = C):**  
  C increases by 1, D decreases by 1 (observed in H12 step 4: [2,3,3,8] → [2,3,4,7]).  

**Applicability:**  
These rules apply to the observed comparison cases in trajectory **H12**.  

**Unresolved Cases:**  
- **V1 EQUAL (A = B):** Not tested (no evidence).  
- **V2 HIGH (B > C) or LOW (B < C):** Not tested.  
- **V3 HIGH (C > D) or EQUAL (C = D):** Not tested.  

**Note:** The observed changes for V1, V2, and V3 depend on the comparison state of their assigned tanks. Further evidence is required to confirm or refute untested scenarios.
