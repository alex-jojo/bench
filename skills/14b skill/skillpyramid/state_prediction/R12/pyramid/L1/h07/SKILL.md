---
name: state-prediction-r12-h07
description: |
  Provisional Skill for Trajectory H07 with CD toggle reuse
---

### Provisional Skill for Trajectory H07

**Supported Rules:**
- **K2 (CD):**  
  [reuse skill: toggle-cd-track | when: K2 pressed | provides: toggle CD track based on pre-press relationship]  
  *Evidence:*  
    - Step 2: CD was direct → removed.  
    - Step 6: CD was disconnected → added.  

- **K1 (AB):**  
  - *If the inspection pair AB is **indirect** (connected via other stations), add AB.*  
  - *If the inspection pair AB is **disconnected** (no path), add AE (a track from A to E).*  
  - *Evidence:*  
    - Step 7: AB was indirect (via D) → added AB.  
    - Step 1: AB was disconnected → added AE.  

**Unresolved Cases:**  
- **K3 (BE):**  
  - No consistent rule derived from the trajectory.  
    - Step 4: BE disconnected → added BD.  
    - Step 5: BE indirect (via D) → removed CE.  
    - These actions are ambiguous and may depend on other factors not captured by the inspection pair relationship alone.  

**Applicability:**  
- Rules for **K2** are strongly supported by two contrasting states.  
- Rules for **K1** are partially supported (one step for disconnected, one for indirect).  
- **K3** requires further data to establish a reliable pattern.  

**Caveats:**  
- A single step (e.g., step 1 for K1) cannot confirm a rule (e.g., adding AE for disconnected AB).  
- Unobserved scenarios (e.g., K1 when AB is direct) remain untested.  

This skill captures the observed behavior for K2 and K1, while acknowledging uncertainty for K3.
