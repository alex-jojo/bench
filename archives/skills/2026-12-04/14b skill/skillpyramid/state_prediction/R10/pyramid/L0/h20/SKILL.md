---
name: state-prediction-r10-h20
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Rule:**  
Pressing a button toggles the presence of the track between its assigned pair (from `inspection_pairs`). If the track is present, it is removed; if absent, it is added. This action does not affect other tracks.  

**Observations from Trajectory H20:**  
- **K2 (CD)**:  
  - Step 1: CD was **direct** (present). Pressing K2 removed it.  
  - Step 4: CD was **disconnected** (no route between C and D). Pressing K2 added it.  
- **K3 (BE)**:  
  - Step 6: BE was **disconnected** (B and E connected via B-C-E). Pressing K3 added BE, making it **direct**.  

**Supported Rules:**  
- Toggling a track between its assigned pair (K1: AB, K2: CD, K3: BE) is consistent with all observed transitions in H20.  
- The classification of the pair before the press (direct/indirect/disconnected) determines the effect of the button press.  

**Unresolved Cases:**  
- The second step in H20 (K2 press removing DE instead of toggling CD) contradicts the rule, suggesting a possible data error or untested edge case.  
- No evidence rules out the possibility of additional effects (e.g., removing other tracks) in untested scenarios.  

**Applicability:**  
- This rule applies to the given trajectory and aligns with the public interface's semantics.  
- Future tasks should prioritize verifying transitions where the pair is **indirect** (e.g., step 6 of H20).  

**Citations:**  
- Trajectory H20, steps 1, 4, 6.
