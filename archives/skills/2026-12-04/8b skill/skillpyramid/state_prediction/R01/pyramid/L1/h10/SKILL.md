---
name: state-prediction-r01-h10
description: |
  Skill: Button Press Toggles Track Between Specified Stations using track-toggle-classification
---

### Skill: Button Press Toggles Track Between Specified Stations

**Supported Rules:**  
- **Button Press Effect:** Pressing a button toggles the presence of the track between the two stations specified in `inspection_pairs`. For example, pressing **K1** (AB) removes AB if present, or adds it if absent. This applies consistently across all steps in the trajectory.  
- **Applicability:** This rule holds for all button presses in the recorded trajectory, including repeated presses (e.g., K1 pressed multiple times, toggling AB on and off).  

**Observations from Trajectory (H10):**  
- **K1 (AB):**  
  - Step 1: Pressing K1 removes AB (initial presence → absence).  
  - Step 3: Pressing K1 adds AB (absence → presence).  
- **K3 (BE):**  
  - Step 2: Pressing K3 adds BE (initial absence → presence).  
  - Step 4: Pressing K3 removes BE (presence → absence).  
  - Step 7: Pressing K3 adds BE (absence → presence).  
- **K2 (CD):**  
  - Step 6: Pressing K2 removes CD (presence → absence).  

**Unresolved Cases:**  
- **Ambiguity in Track Removal/Addition:** If a track is not explicitly listed in the `after` state, it may imply removal, but this could be due to other steps (e.g., multiple button presses). However, the trajectory confirms that toggling is consistent with the inspection_pairs.  
- **Indirect Connectivity:** The trajectory does not explicitly test indirect routes (e.g., A→C→D vs. A→D). The skill assumes direct track toggling, but indirect paths may still exist if other tracks are present.  

**Example Evidence:**  
- In step 2, pressing K3 (BE) toggles BE, confirming that the button effect is deterministic.  
- The terminal reward (1) indicates the goal was achieved, but the exact tracks achieving it are not fully detailed, leaving indirect connectivity as a possible explanation.  

**Conclusion:**  
The skill is validated by the consistent toggling behavior of the buttons. While indirect routes are not ruled out, the evidence supports the rule that each button press toggles the specified track.

## Workflow
1. **[reuse skill: track-toggle-classification | when: assessing track state and classification | provides: classifies relationship and toggles track]**  
   - Leverages the shared classification and toggle logic to determine pre-press relationship and apply the track change.  
2. **Verify Toggle Outcome:** Confirm the track's presence/absence matches the expected toggle action.  

## Constraints / Guardrails
- Only affects the track specified in the inspection pair.  
- Assumes the same button and relationship always select the same edit.  
- Does not account for indirect paths unless explicitly tracked.
