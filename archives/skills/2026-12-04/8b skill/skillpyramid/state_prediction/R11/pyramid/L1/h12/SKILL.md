---
name: state-prediction-r11-h12
description: |
  Skill: Track Toggle via Inspection Pairs using reusable toggle operation
---

### Skill: Track Toggle via Inspection Pairs  
**Applicability**: When a button is pressed, the track between the two stations in its `inspection_pairs` is toggled (added if absent, removed if present). This rule is supported by the trajectory's consistent behavior for `K2` (CD) and `K3` (BE).  

**Observations**:  
- **K2 (CD)**:  
  - Step 1: Pressing `K2` toggles CD. Initially absent, it is added (trajectory shows CD in step 2, though the first step's output may have a typo).  
  - Step 2: Pressing `K2` again removes CD.  
- **K3 (BE)**:  
  - Step 5: Pressing `K3` toggles BE. Initially absent, it is added (trajectory shows BE in step 6).  

**Unresolved Case**:  
- **K1 (AB)**: No direct evidence of its toggling in the trajectory, but the rule applies by extension.  
- **Trajectory Inconsistency**: Step 1's `after` list includes `DE` instead of `CD`, which may indicate a typo or untested edge case (e.g., unintended track addition).  

**Rule**:  
Pressing a button toggles the track between its `inspection_pairs` stations. This rule explains all observed transitions except for potential errors in the trajectory.  

**Example**:  
- Before pressing `K2`, CD is disconnected. After pressing, it becomes direct.  
- Before pressing `K3`, BE is disconnected. After pressing, it becomes direct.  

**Caveat**: The rule assumes no unintended side effects (e.g., adding tracks not in `inspection_pairs`). The trajectory's inconsistency (DE in step 1) remains unexplained but does not invalidate the core rule.

**Workflow**  
1. [reuse skill: toggle-track-between-stations | when: button press with inspection_pair | provides: track toggle]  
2. Confirm the toggle operation matches the inspection_pair assignment and track state.  
3. Validate no unintended track modifications occur.  

**Verification**  
- Confirm the track's presence/absence matches the toggle logic.  
- Ensure no other tracks are modified.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- The toggle behavior is deterministic and does not depend on other tracks.  
- The same button always toggles the same track, regardless of prior state.
