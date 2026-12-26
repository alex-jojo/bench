---
name: state-prediction-r06-h18
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Supported Rules:**
- **K1 (AB):**  
  - If **direct** (AB is present), **remove AB**.  
  - If **disconnected** (no path between A and B), **add AB**.  
  - *Untested:* Indirect (connected via other stations) → observed to add CD in one case, but no consistent rule inferred.

- **K2 (CD):**  
  - If **indirect** (C and D connected via other stations), **remove AC** (observed in step H18-1).  
  - If **direct** (CD is present), **add BC** (observed in step H18-7).  
  - *Untested:* Disconnected (no path between C and D).

- **K3 (BE):**  
  [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]

**Evidence:**  
- **K1** tested in steps H18-5 (disconnected → add AB), H18-6 (direct → remove AB).  
- **K2** tested in steps H18-1 (indirect → remove AC), H18-7 (direct → add BC).  
- **K3** tested in steps H18-3 (direct → remove BE), H18-4 (disconnected → remove AE).  

**Unresolved Cases:**  
- Indirect relationships for K2 and K3 have no observed rules.  
- The target tracks for edits (e.g., AC, BC, AE) are specific to the trajectory and may not generalize.  

**Application:**  
Use the tested rules for direct/disconnected states. For indirect states, avoid assumptions; further data is needed.
