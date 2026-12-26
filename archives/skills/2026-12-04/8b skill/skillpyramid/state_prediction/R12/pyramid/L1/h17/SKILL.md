---
name: state-prediction-r12-h17
description: |
  Skill: Button Press Toggles Direct Track, with Indirect Routes Depending on Map State
---

### Skill: Button Press Toggles Direct Track, with Indirect Routes Depending on Map State

**Supported Rules:**  
- **Toggling Mechanism:** Pressing a button (e.g., K1, K2, K3) toggles the direct track between the two stations in its inspection_pair. If the track exists before the press, it is removed; if absent, it is added.  

**Applicability:**  
- The rule applies to all button presses in the instance.  
- The classification depends on the **current state of the map** before the press.  

**Unresolved Cases:**  
- **Indirect Route Detection:** Delegates to a dedicated tracker for consistent connectivity evaluation.  

**Evidence from Trajectory H17:**  
- **K2 (CD):** Toggled CD's presence (present → absent → present).  
- **K1 (AB):** Toggled AB's presence (absent → present → absent).  
- **K3 (BE):** Toggled BE's presence (present → absent → present).  
- **Indirect Routes:** Observed in step 7 (B and E connected via A) and step 3 (A and B disconnected).  

**Workflow**  
1. **Toggle Track:** Pressing a button (e.g., K1) toggles the direct track between its inspection_pair (e.g., AB).  
2. **Classify Relationship:**  
   ```text
   [reuse skill: track-relationship-checker | when: map state is known | provides: direct/indirect/disconnected classification]
   ```  
   - The tracker evaluates the current map state and inspection_pair to determine the relationship.  

**Verification**  
- Confirm the classification matches the current map state and inspection_pair.  
- Validate that indirect paths are evaluated through all possible intermediate stations.  

**Constraints / Guardrails**  
- Assumes tracks are undirected (AB = BA).  
- Requires a complete and accurate map state for reliable classification.  
- Does not account for button press effects—only evaluates the current map state.  

**Output**  
- The classification result ("direct", "indirect", or "disconnected") based on the map state and inspection_pair.
