---
name: state-prediction-r11-h03
description: |
  Skill: Track Connectivity Classification Based on Button Effects
---

### Skill: Track Connectivity Classification Based on Button Effects

**Supported Rules:**
1. **Direct Connection:** If the track corresponding to the button's assigned pair is present in the current map, the pair is classified as *direct*.  
   - Example: In trajectory H03, pressing **K1** (AB) when AB is present (before step 1) results in a *direct* classification.  
   - **Applicability:** When the button's track is explicitly present in the map before the press.

2. **Indirect Connection:** If the track is absent but the stations are connected via other tracks, the pair is classified as *indirect*.  
   - Example: Before pressing **K3** (BE) in step 3, BE is absent, but B and E are connected through B-C-D-E. This results in an *indirect* classification.  
   - **Applicability:** When the button's track is absent but alternative paths exist.

3. **Disconnected:** If the track is absent and no alternative paths exist, the pair is classified as *disconnected*.  
   - Example: Before pressing **K2** (CD) in step 2, CD is absent, and C/D are not connected via other tracks. This results in a *disconnected* classification.  
   - **Applicability:** When the button's track is absent and no indirect routes exist.

**Unresolved Cases:**
- **Multiple Paths:** If multiple routes exist (e.g., AB and AC both present), the classification remains *direct* as long as the direct track exists.  
- **Dynamic State Changes:** The same button can toggle the track's presence, altering classifications between steps (e.g., K1 toggles AB, leading to *direct* → *indirect* transitions).  

**Evidence from Trajectory H03:**  
- **K1 (AB):** Direct (step 1), Indirect (step 4).  
- **K2 (CD):** Disconnected (step 2), Direct (step 5).  
- **K3 (BE):** Indirect (step 3), Direct (step 6).  

**Workflow:**
1. [reuse skill: toggle-track-between-stations | when: button press | provides: updated track state]
2. Identify the button press and its assigned station pair (e.g., K1 → AB).  
3. Check the presence of the track between the pair in the updated map.  
4. Evaluate connectivity based on the updated state:  
   - If the track is present → *direct*.  
   - If the track is absent but alternative paths exist → *indirect*.  
   - If the track is absent and no alternative paths exist → *disconnected*.  

**Verification:**  
- Confirm the classification matches the updated track state.  
- Ensure no other tracks are modified beyond the inspection_pair assignment.  

**Constraints / Guardrails:**  
- Only the track specified in `inspection_pairs` is modified.  
- The toggle behavior is deterministic and applies only to the track specified in `inspection_pairs`.  
- The same button always toggles the same track, regardless of prior state.  

**Output:**  
- Classification result (*direct*, *indirect*, or *disconnected*) based on the updated track state.  
- No changes to tracks outside the inspection_pair assignment.
