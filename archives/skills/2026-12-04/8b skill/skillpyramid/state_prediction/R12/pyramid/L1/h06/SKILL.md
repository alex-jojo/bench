---
name: state-prediction-r12-h06
description: |
  Skill Output with relationship classification using track-relationship-checker
---

### Skill Output

**Skill:**  
Pressing a button toggles the track between the two stations specified in its `inspection_pairs` entry. This action is evaluated using the `track-relationship-checker` to determine the relationship state (direct/indirect/disconnected) before and after the toggle.  

**Applicability:**  
- Valid for all button presses in the instance.  
- Resolves the effect of a single button press on the specified track.  
- Works even when other tracks are modified in the same trajectory.  

**Unresolved Cases:**  
- **Indirect/Disconnection Analysis:** The classification of station pairs depends on the full track map, which may involve multiple button presses. A single button press alone cannot determine connectivity unless it directly affects the pair.  
- **Ambiguity in Trajectory:** Intermediate steps in a trajectory may involve multiple edits, and a single button press’s effect must be isolated.  

**Citation:**  
- Trajectory **H06** demonstrates that pressing **K3** toggles **BE** (e.g., step 5 removes **BE**, step 6 adds **BE**).  
- The rule is consistent with the terminal reward (success) achieved via toggling tracks.  

**Example:**  
If the initial map includes **BE**, pressing **K3** removes it. If **BE** is absent, pressing **K3** adds it. This rule holds despite other tracks being modified in the same trajectory.

[reuse skill: track-relationship-checker | when: before/after toggle | provides: direct/indirect/disconnected classification]
