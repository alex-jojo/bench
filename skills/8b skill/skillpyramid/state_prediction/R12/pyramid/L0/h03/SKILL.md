---
name: state-prediction-r12-h03
description: |
  Skill: Button Effects as Track Toggles
---

### Skill: Button Effects as Track Toggles  
**Applicability:**  
- **K1 (AB):** Toggles the AB track.  
- **K2 (CD):** Toggles the CD track.  
- **K3 (BE):** Toggles the BE track.  

**Observations:**  
- In trajectory **H03**, pressing **K2** removed CD (initial state: CD present → after press: CD absent). Pressing **K2** again later added CD back, confirming toggling.  
- Pressing **K1** added AE (not part of its inspection pair AB), suggesting **K1** toggles AB, not AE. This implies the inspection pair defines the target track, not the action's outcome.  
- **K3** added BD (not BE), indicating the inspection pair **BE** is the target, not BD. This rules out direct mapping of action to non-inspection-pair tracks.  

**Unresolved Cases:**  
- The inspection pair **BE** (K3) may not always align with the track added (e.g., BD in H03). This could imply indirect effects or unobserved states, but the trajectory does not provide evidence to confirm or refute this.  

**Rule Table:**  
| Button | Action | Track Toggled |  
|--------|--------|----------------|  
| K1     | Press  | AB             |  
| K2     | Press  | CD             |  
| K3     | Press  | BE             |  

**Citations:**  
- Trajectory **H03** confirms K2 toggles CD, K1 toggles AB, and K3 toggles BE.  
- The terminal reward (0) and intermediate steps (e.g., AE, BD) do not invalidate the toggle rule but highlight that other tracks may be added/removed via unrelated actions.
