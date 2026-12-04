---
name: state-prediction-r12-h20
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Supported Rules:**

- **K1 (AB):** Toggles the track between A and B.  
  - *Evidence:* In steps 5 and 6, pressing K1 added AB when it was absent and removed AB when it was present.  
  - *Unresolved Case:* Step 1 contradicts this rule (pressed K1 added AE instead of AB), but this may reflect an earlier, untested state or a data inconsistency.

- **K2 (CD):** [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: Toggle CD track based on relationship]
  - *Evidence:* Steps 2 and 4 show CD added and removed on consecutive presses of K2.  
  - *Unresolved Case:* No conflicting observations for K2.

- **K3 (BE):** Adds a track between A and D when BE is present.  
  - *Evidence:* Step 3 added AD after BE was already present.  
  - *Unresolved Case:* This effect is untested in other states (e.g., when BE is absent or disconnected).

**Unresolved Cases:**
- The effect of K3 (BE) is not fully validated. Step 3 shows AD added, but no other observations confirm or refute this pattern.  
- Step 1’s K1 press (adding AE instead of AB) remains unexplained and may reflect an untested scenario or data inconsistency.  

**Conclusion:**  
Press **K1** to toggle the track between **A and B**.  
Press **K2** to toggle the track between **C and D** based on relationship state (direct/indirect/disconnected).  
Press **K3** to add the track between **A and D** when **BE** is present.
