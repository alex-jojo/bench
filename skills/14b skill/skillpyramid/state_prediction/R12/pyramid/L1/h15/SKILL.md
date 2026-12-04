---
name: state-prediction-r12-h15
description: |
  Provisional Skill for Trajectory H15 with CD Toggle Reuse
---

### Provisional Skill for Trajectory H15

**Observed Behavior:**  
- **K1 (AB):**  
  - **Adds AB** when absent (Step 1).  
  - **Removes BE** when present (Step 3).  
- **K3 (BE):**  
  - **Adds AD** when absent (Step 2).  
  - **Removes AD** when present (Step 4).  

**Supported Rules:**  
- Pressing **K1** toggles **AB** (add/remove) and **BE** (add/remove) depending on the current state.  
- Pressing **K3** toggles **AD** (add/remove) and **BE** (add/remove) depending on the current state.  
- Pressing **K2** triggers [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: CD track toggle] to handle CD track changes based on pre-press relationship state.

**Applicability:**  
- These patterns are derived from the **trajectory H15**.  
- **Unconfirmed**: Whether K1/K3 always affect **AB/BE** or **AD/BE** in other contexts.  
- **Ruled Out**: K1/K3 do **not** consistently toggle only their assigned pair (AB/BE or BE).  

**Unresolved Cases:**  
- The effect of K1/K3 on tracks **outside** their inspection pairs (e.g., AD for K1, AC for K3) is untested.  
- No evidence confirms whether these actions are deterministic or context-dependent.  

**Citations:**  
- **Step 1:** K1 adds AB (before: no AB; after: AB added).  
- **Step 2:** K3 adds AD (before: no AD; after: AD added).  
- **Step 3:** K1 removes BE (before: BE present; after: BE removed).  
- **Step 4:** K3 removes AD (before: AD present; after: AD removed).  

**Note:** This skill reflects **observed patterns** in H15 but may not generalize without further evidence.
