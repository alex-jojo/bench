---
name: state-prediction-r03-h19
description: |
  Skill: Button Effects and Relationship Classification with Track Presence Check
---

### Skill: Button Effects and Relationship Classification

**Supported Rules:**  
- **K1 (AB):** Toggles the AB track.  
- **K2 (CD):** Toggles the CD track.  
- **K3 (BE):** Toggles the BE track.  

**Applicability:**  
Each button press toggles the track corresponding to its inspection pair. The effect depends on the current state of the track (present/absent).  

**Pre-Press Relationship Classification:**  
[reuse skill: track-presence-check | when: pre-press track state evaluation | provides: direct/indirect/disconnected classification]

**Trajectory Evidence (H19):**  
- **Step 1 (K3):** Before press, BE is present (direct). Pressing K3 removes it (disconnected).  
- **Step 2 (K3):** Before press, BE is absent (disconnected). Pressing K3 adds it (direct).  
- **Step 4 (K1):** Before press, AB is present (direct). Pressing K1 removes it (disconnected).  
- **Step 5 (K2):** Before press, CD is present (direct). Pressing K2 removes it (disconnected).  

**Unresolved Case:**  
- If a track is absent but alternative routes exist (e.g., DE added via K3 in Step 2), the relationship might be **indirect**. However, the trajectory does not clarify how DE is added, suggesting possible untested scenarios where button presses affect non-inspection-pair tracks.  

**Conclusion:**  
The skill confirms that button presses toggle their inspection-pair tracks. Pre-press relationships are **direct** if the track is present, **disconnected** if absent and no alternate routes exist. Indirect relationships require further analysis of the map's connectivity.

**Workflow**  
1. Use [reuse skill: track-presence-check] to classify the pre-press relationship of the inspection pair.  
2. Apply the button press to toggle the inspection-pair track.  
3. Update the map state based on the toggle operation.  

**Verification**  
- Confirm the pre-press classification matches the track-presence-check output.  
- Validate that the button press correctly toggles the inspection-pair track.  

**Constraints / Guardrails**  
- Relies on track-presence-check for accurate relationship classification.  
- Assumes the map state is accurate and up-to-date.  
- Only evaluates inspection-pair tracks for classification; indirect paths require separate analysis.  

**Output**  
- Updated map state after the button press.  
- Classification of the pre-press relationship (direct/indirect/disconnected) via track-presence-check.
