---
name: state-prediction-r07-h02
description: |
  Skill: Button Action Rules and Pre-Press Relationship Classification with Reuse
---

### Skill: Button Action Rules and Pre-Press Relationship Classification

**Supported Rules:**
- **K1 (AB):** [reuse skill: toggle-inspection-pair-track | when: K1 pressed | provides: toggle AB track]
- **K2 (CD):** [reuse skill: toggle-inspection-pair-track | when: K2 pressed | provides: toggle CD track]
- **K3 (BE):** [reuse skill: toggle-inspection-pair-track | when: K3 pressed | provides: toggle BE track]

**Applicability:**  
These rules are derived from the trajectory's observed transitions. For example:  
- Pressing **K1** in the initial state (AB, AD, BD) toggles **AB** (step 3).  
- Pressing **K2** toggles **CD** (step 2), then later toggles it again (step 5).  
- Pressing **K3** toggles **BE** (step 1), then toggles it again (step 4).  

**Pre-Press Relationship Classification:**  
- **K1 (AB):** Before pressing, **AB** is **direct** (track exists).  
- **K2 (CD):** Before pressing, **CD** is **disconnected** (no track exists).  
- **K3 (BE):** Before pressing, **BE** is **disconnected** (E is isolated).  

**Unresolved Cases:**  
- The relationship between the inspection pair and the toggled track (e.g., K1 toggles AB instead of CE) is now explicitly defined by the reuse skill.  
- The terminal reward (success) confirms that the sequence of toggles achieves the goal, but individual steps may have had unintended consequences (e.g., toggling AB in step 4).  

**Example Evidence:**  
- Trajectory **H02** shows K3 toggling BE, which connects E to B, resolving the disconnected state of BE (E) in step 1.  

This skill assumes the same button-action mapping applies consistently across states, but further testing is needed to confirm edge cases (e.g., toggling a track already present).
