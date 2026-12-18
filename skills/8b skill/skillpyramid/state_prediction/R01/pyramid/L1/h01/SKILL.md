---
name: state-prediction-r01-h01
description: |
  Skill: Button Effects and Pre-Press Relationships with Reuse
---

### Skill: Button Effects and Pre-Press Relationships

**Rules:**  
- **Button Press Action:** Each button toggles the existence of the track between its inspection pair.  
  - **K1 (AB):** Toggles the AB track.  
  - **K2 (CD):** Toggles the CD track.  
  - **K3 (BE):** Toggles the BE track.  

**Applicability:**  
- The rule applies to all button presses in this instance.  

**Unresolved Cases:**  
- **Ambiguity in Alternative Routes:** If multiple paths exist, the classification remains "indirect" as long as a path exists.  
- **Edge Cases:** If the inspection pair's track is absent and no alternative routes exist, the relationship is "disconnected."  

**Workflow**  
1. [reuse skill: track-presence-and-connectivity-checker | when: evaluating pre-press state | provides: direct/indirect/disconnected classification]  
2. Apply button press action (toggle track) based on inspection pair.  

**Verification**  
- Confirm the classification matches the current map state and connectivity rules.  
- Validate against observed transitions in trajectories (e.g., H05, H12).  

**Constraints / Guardrails**  
- Requires complete knowledge of the current track configuration.  
- Cannot infer connectivity without explicit track data.  
- Assumes tracks are undirected (AB = BA).  

**Output**  
- **Direct**: Track exists between the inspection pair.  
- **Indirect**: Track is absent but stations are connected via other tracks.  
- **Disconnected**: Track is absent and no alternative routes exist.
