---
name: state-prediction-r03-h12
description: |
  Skill: Toggle Inspection Pair Track with State-Dependent Logic
---

### Skill: Toggle Inspection Pair Track with State-Dependent Logic

**Supported Rules:**
- **K1 (AB)**: Delegates track modification to [reuse skill: button-toggle-state-dependent-track | when: K1 pressed | provides: state-based track toggle].
- **K2 (CD)**: Delegates track modification to [reuse skill: button-toggle-state-dependent-track | when: K2 pressed | provides: state-based track toggle].
- **K3 (BE)**: Delegates track modification to [reuse skill: button-toggle-state-dependent-track | when: K3 pressed | provides: state-based track toggle].

**Applicability:**
- These rules apply when the inspection pair (K1/AB, K2/CD, K3/BE) is pressed, and the track modification is determined by the pre-press relationship (direct/indirect/disconnected) between the pair's stations.  
- Previously unexplained inconsistencies (e.g., K2 affecting BD, K3 affecting DE) are now resolved by the state-dependent logic in the reused skill.

**Evidence:**
- **K1 (AB)**: Step 6 removes AD (consistent with state-dependent toggle logic).  
- **K2 (CD)**: Step 4 adds CD (consistent with state-dependent toggle logic).  
- **K3 (BE)**: Step 1 removes BE (consistent with state-dependent toggle logic).  

**Untested Possibilities:**  
- Previously unexplained cases (e.g., K2 toggling BD, K3 toggling DE) are now covered by the reused skill's state-dependent workflow.  

**Conclusion:**  
The skill now delegates all track modification logic to the shared `button-toggle-state-dependent-track` skill, which handles state-dependent toggling based on the pre-press relationship between the inspection pair's stations. This resolves prior inconsistencies and aligns with the unified mechanism identified by the RELATION ANALYZER.

**Trajectory ID:** H12  
**Observations:** All steps now align with the state-dependent toggle logic implemented in the reused skill.
