---
name: state-prediction-r06-h08
description: |
  Provisional Skill for Trajectory H08
---

### Provisional Skill for Trajectory H08

**Supported Rules:**
- **K3 (BE)** toggles the **BE** track via [reuse skill: button-toggle-be-track | when: K3 pressed | provides: BE track toggle].
  - *Evidence:*  
    - Step 3: Pressing K3 adds **BE** (before: no BE; after: BE present).  
    - Step 6: Pressing K3 removes **BE** (before: BE present; after: BE absent).  
  - *Conclusion:* K3 consistently toggles the **BE** track through the atomic operation defined in `button-toggle-be-track`.  

- **K1 (AB)** adds **CD** when pressed.  
  - *Evidence:*  
    - Step 4: Pressing K1 adds **CD** (before: no CD; after: CD present).  
  - *Note:* This is the only observed effect of K1 in this trajectory.  

- **K2 (CD)** has **inconsistent effects** based on the state.  
  - *Evidence:*  
    - Step 1: Pressing K2 removes **AC** (unrelated to CD).  
    - Step 2: Pressing K2 adds **DE** (unrelated to CD).  
    - Step 5: Pressing K2 adds **BC** (unrelated to CD).  
  - *Unresolved:* The relationship between K2 and its inspection pair **CD** is unclear. The button appears to manipulate **other tracks** (AC, DE, BC) in this trajectory, violating the assumption that K2 should affect **CD**. This may indicate an error in the data or an untested interaction.  

**Unresolved Cases:**  
- The effect of **K2 (CD)** remains unexplained. The trajectory shows no consistent pattern of toggling **CD** or related tracks.  
- The removal of **AC** in Step 1 (K2) and addition of **DE** in Step 2 (K2) suggest that the button may interact with other tracks, but this is unconfirmed.  

**Application:**  
- Use **K3** to toggle **BE** via `button-toggle-be-track` (direct effect).  
- Use **K1** to add **CD** (observed effect).  
- **K2** is unreliable; avoid unless further data clarifies its behavior.  

**Cited Trajectory:** H08 (Steps 1–6).
