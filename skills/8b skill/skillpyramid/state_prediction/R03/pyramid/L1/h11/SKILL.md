---
name: state-prediction-r03-h11
description: |
  Skill: Button Press Effects and Relationship Classification with Track Presence Check
---

### Skill: Button Press Effects and Relationship Classification

**Supported Rules:**  
- **K1 (AB):** Toggles the track between A and B.  
- **K2 (CD):** Toggles the track between C and D.  
- **K3 (BE):** Toggles the track between B and E.  

**Applicability:**  
Each button press toggles the presence of the track between its assigned stations. Relationship classification (direct, indirect, disconnected) depends on the state of the map before the press.  

**Observations from Trajectory (H11):**  
1. **K1 (AB) in Step 1:**  
   - **Before:** Tracks `AD`, `BD`, `BE`.  
   - **Relationship:** A and B are **disconnected** (no direct track AB).  
   - **Effect:** Pressing K1 removes AB (if present) or adds it (if absent). However, the after-tracks show BE is removed, suggesting an untested possibility that the button might also affect other tracks (e.g., indirect removal via network changes).  

2. **K2 (CD) in Step 2:**  
   - **Before:** Tracks `AD`, `BD`.  
   - **Relationship:** C and D are **disconnected** (no direct track CD).  
   - **Effect:** Pressing K2 removes CD (if present) or adds it (if absent). The after-tracks show CD is removed, aligning with the rule.  

3. **K3 (BE) in Step 4:**  
   - **Before:** Tracks `AC`, `AD`, `DE`.  
   - **Relationship:** B and E are **disconnected** (no direct track BE).  
   - **Effect:** Pressing K3 removes BE (if present) or adds it (if absent). The after-tracks show BE is removed, aligning with the rule.  

**Unresolved Cases:**  
- **K1 (AB) in Step 1:** The removal of BE (not AB) suggests an untested possibility that button presses might indirectly affect other tracks (e.g., via network dependencies). However, this is not explicitly ruled out by the problem's rules.  
- **Goal Failure:** The terminal reward (0) indicates the goal `["AC", "AD", "CD"]` was not achieved, possibly due to extra tracks (e.g., DE, AE) or incomplete steps.  

**Conclusion:**  
The skill confirms that button presses toggle their assigned tracks. Relationships are classified based on direct connectivity. However, the trajectory reveals untested scenarios where button presses might indirectly alter other tracks, requiring further analysis.

[reuse skill: track-presence-check | when: pre-press inspection | provides: direct/indirect/disconnected classification]

**Workflow:**  
1. **Pre-Press Inspection:**  
   - Use [reuse skill: track-presence-check | when: pre-press inspection | provides: direct/indirect/disconnected classification] to classify the relationship of the inspection pair (e.g., AB, CD, BE) based on the current track map.  
2. **Button Press Effect:**  
   - Toggle the presence of the track corresponding to the button's inspection pair (e.g., K1 toggles AB).  
3. **Post-Press Analysis:**  
   - Verify the new track state and re-evaluate connectivity for affected stations.  

**Verification:**  
- Confirm the pre-press relationship classification matches the track-presence-check output.  
- Validate that the button press toggles the correct track and updates the map state accordingly.  

**Constraints / Guardrails:**  
- Assumes the track-presence-check skill accurately reflects the current map state.  
- Only toggles the track explicitly assigned to the button (e.g., K1 only affects AB).  
- Does not account for indirect track modifications beyond the explicitly toggled track.
