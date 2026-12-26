---
name: state-prediction-r12-h08
description: |
  Provisional Skill for Instance with CD Toggle Reuse
---

### Provisional Skill for Instance

**Button Actions Based on Inspection Pair Relationship:**

- **K2 (CD):**
  - **Direct/Indirect/Disconnected:** [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: CD track toggled based on pre-press relationship]
    *Standardized behavior aligns with documented K2 consistency across trajectories (h02, h03, h14, h19). Replaces prior inconsistent logic.*

- **K3 (BE):**
  - **Direct (BE present):** Add AD.  
    *Observed in H08 step 2: AD added when B-E were directly connected.*
  - **Disconnected (B-E not connected):** Add BD.  
    *Observed in H08 step 6: BD added when B-E were disconnected. Step 5 (removal of CE) is inconsistent and unexplained.*

- **K1 (AB):**
  - **Direct (AB present):** Remove BE.  
    *Observed in H08 step 3: BE removed when A-B were directly connected.*

**Unresolved Cases:**
- **K3 (BE) when disconnected:** The edit (add BD vs. remove CE) is inconsistent. No pattern is evident from the trajectory.
- **K2 (CD) when indirect:** Original rule (remove AC) replaced by standardized CD toggle per shared skill.

**Applicability:**  
The rules for K1 and K2 are supported by trajectory H08. K3's behavior is partially supported but inconsistent. Further data would be needed to confirm or refute the K3 rules.
