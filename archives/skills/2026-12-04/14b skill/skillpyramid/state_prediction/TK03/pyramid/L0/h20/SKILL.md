---
name: state-prediction-tk03-h20
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A and B):** When **A is LOW** compared to B (A < B), opening V1 **increases B by 1**.  
  - *Evidence:* Trajectory H20 steps 4 and 6 (before: [0,9,5,6] → after: [0,10,5,5]; before: [0,10,4,4] → after: [0,11,4,4]).

- **V3 (C and D):**  
  - If **C is EQUAL** to D (C = D), opening V3 **decreases C by 1**.  
    - *Evidence:* Trajectory H20 steps 1 and 3 (before: [2,8,6,6] → after: [1,8,5,6]; before: [0,9,6,6] → after: [0,9,5,6]).  
  - If **C is LOW** compared to D (C < D), opening V3 **increases C by 1**.  
    - *Evidence:* Trajectory H20 step 2 (before: [1,8,5,6] → after: [0,9,6,6]).

**Unresolved Cases:**
- **V2 (B and C):** No consistent rule is established for when **B is HIGH** compared to C (B > C). In trajectory H20, opening V2 in this state sometimes had **no effect** (step 7: [0,11,4,5] → [0,11,4,5]) and once **increased D by 1** (step 8: [0,11,4,5] → [0,11,4,6]). This inconsistency suggests further testing is needed to determine V2's behavior in this scenario.

**Applicability:**  
The rules for V1 and V3 apply to their respective comparison states based on the observed trajectory. V2's behavior remains unverified for the HIGH case and should be tested in isolation to confirm.
