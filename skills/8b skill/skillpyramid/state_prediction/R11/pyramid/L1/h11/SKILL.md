---
name: state-prediction-r11-h11
description: |
  Skill: Track Relationship Classification Based on Current Map State with Reused Toggle Operation
---

### Skill: Track Relationship Classification Based on Current Map State

**Supported Rules:**  
- **Direct:** If the track between the two stations in the inspection pair exists, the relationship is direct.  
- **Indirect:** If the track is absent but the stations are connected through other stations, the relationship is indirect.  
- **Disconnected:** If no path exists between the stations (track absent and no alternative routes), the relationship is disconnected.  

**Applicability:**  
This rule applies to all button presses (K1, K2, K3) in the instance. The classification depends on the **current state of the track** and the **connectivity of the map** before the button press.  

**Unresolved Cases:**  
- If the track is absent and the stations are connected via multiple paths, the classification remains *indirect*.  
- If the track is absent and the stations are disconnected, the classification is *disconnected*.  

**Workflow**  
1. [reuse skill: toggle-track-between-stations | when: track presence check | provides: current track state]  
2. Identify the button press and its assigned station pair (e.g., K1 → AB).  
3. Check if the track between the pair exists in the current map using the toggled state.  
4. Determine connectivity through other stations via graph traversal.  
5. Classify as direct, indirect, or disconnected based on the above checks.  

**Verification**  
- Confirm the track's presence/absence matches the toggle logic.  
- Ensure no other tracks are modified.  
- Validate connectivity analysis against the current map state.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified by the toggle operation.  
- The classification depends solely on the state **before** the button press.  
- The same button always toggles the same track, regardless of prior state.  

**Output**  
- Classification result: direct, indirect, or disconnected.  
- No changes to tracks outside the inspection_pair assignment.
