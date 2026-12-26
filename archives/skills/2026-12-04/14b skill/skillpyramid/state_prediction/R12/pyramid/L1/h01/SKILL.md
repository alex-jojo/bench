---
name: state-prediction-r12-h01
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Observed Effects:**

- **K2 (CD):**  
  [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: Toggle CD track based on relationship state]  
  *Supported by:* Trajectory H01 steps 1 and 3.  
  *Untested:* Whether K2 affects other tracks (e.g., not CD) in different states.

- **K1 (AB):**  
  - **Effect depends on AB's pre-press state:**  
    - If AB is **disconnected** (e.g., step 2), pressing K1 adds a track connected to **A** (e.g., AE).  
    - If AB is **indirect** (e.g., step 5), pressing K1 adds **AB** directly.  
    - If AB is **direct** (e.g., step 6), pressing K1 removes AB.  
  - *Supported by:* Trajectory H01 steps 2, 5, and 6.  
  - *Unresolved:* Why K1 added AE in step 2 instead of AB (contradicts inspection pair). No evidence rules out alternative explanations (e.g., adding a track connected to A).

- **K3 (BE):**  
  - **Adds a track connected to A** (e.g., AD in step 4) when BE is **direct**.  
  - *Supported by:* Trajectory H01 step 4.  
  - *Unresolved:* No evidence connects this to BE (inspection pair). Could be unrelated or a different rule.

**Summary:**  
- K2 reliably toggles CD via reusable skill.  
- K1 and K3 have inconsistent effects tied to pre-press states but lack clear alignment with their inspection pairs.  
- Further data is needed to confirm or rule out alternative explanations for K1 and K3.
