---
name: state-prediction-r11-h17
description: |
  Provisional Skill for Trajectory H17
---

### Provisional Skill for Trajectory H17

**Supported Rules:**

- **K1 (AB):**  
  When **A and B are indirectly connected** (e.g., via D), pressing **K1** adds the direct track **AB**.  
  - *Evidence:* Step 2 of H17 (before: AD, BC, BD; after: AB added).

- **K2 (CD):**  
  When **C and D are indirectly connected** (e.g., via B), pressing **K2** adds the direct track **CD**.  
  - *Evidence:* Step 3 of H17 (before: AD, BC, BD, BE; after: CD added).

- **K3 (BE):**  
  - **If B and E are indirectly connected** (e.g., via C), pressing **K3** removes the track **CE**.  
    - *Evidence:* Step 1 of H17 (before: CE present; after: CE removed).  
  - **If B and E are directly connected** (e.g., via BE), pressing **K3** adds the track **AC**.  
    - *Evidence:* Step 4 of H17 (before: BE present; after: AC added).  

**Unresolved Cases:**  
- The target track for K3 when the relationship is direct (e.g., BE) is **AC** in this instance, but this is untested in other contexts.  
- The rule for K3 when the relationship is indirect (e.g., B-E via C) always removes **CE**, but this may not generalize without further evidence.  

**Applicability:**  
- Rules for K1 and K2 are consistent with the trajectory.  
- K3’s behavior is inferred from limited data and may vary in other states.  

**Trajectory Citations:**  
- K1: Step 2 (H17)  
- K2: Step 3 (H17)  
- K3: Steps 1 and 4 (H17)  

This skill captures the observed patterns but requires further validation for K3’s edge cases.
