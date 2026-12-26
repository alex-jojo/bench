---
name: state-prediction-r01-h18
description: |
  Provisional Skill for Button Actions in Instance H18
---

### Provisional Skill for Button Actions in Instance H18

**Observed Rules:**

1. **K1 (AB):**
   - **Direct (AB present):** [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove direct track AB]
   - **Disconnected (no path between A and B):** [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add direct track AB]
   - **Indirect (path exists but no direct AB):** [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

2. **K2 (CD):**
   - **Direct (CD present):** [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove direct track CD]
   - **Disconnected (no path between C and D):** [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add direct track CD]
   - **Indirect (path exists but no direct CD):** [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

3. **K3 (BE):**
   - **Direct (BE present):** [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove direct track BE]
   - **Disconnected (no path between B and E):** [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add direct track BE]
   - **Indirect (path exists but no direct BE):** [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

**Unresolved Cases:**
- The target track for edits (e.g., AE for K1, AD for K2) is not explicitly tied to the inspection pair (AB, CD, BE) but depends on the current map state.  
- No evidence exists for K3 when the relationship is disconnected (no path between B and E).  
- The rules are based on a single trajectory (H18) and may not generalize.  

**Application:**  
Use the [reuse skill: track-toggle-based-on-relationship] for direct/disconnected relationship edits and [reuse skill: indirect-path-modification] for indirect cases. Always verify with additional trajectories to confirm consistency.
