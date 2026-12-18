---
name: state-prediction-r03-h17
description: |
  Skill: Button Toggle and Relationship Classification with Track Presence Check
---

### Skill: Button Toggle and Relationship Classification  
- **Rule:** Pressing a button toggles the track between its inspection pair (e.g., `K3` toggles `BE`).  
- **Pre-Press Relationship:** Determined via track presence analysis.  

[reuse skill: track-presence-check | when: pre-press state evaluation | provides: direct/indirect/disconnected classification]

## Workflow  
1. **Evaluate Pre-Press Relationship:**  
   - Use `track-presence-check` to determine if the inspection pair's track exists (direct), is absent but connected via other tracks (indirect), or is completely disconnected.  
2. **Apply Button Press Effect:**  
   - Toggle the track corresponding to the inspection pair (e.g., `K3` toggles `BE`).  
   - Update the map state based on the toggle.  

## Verification  
- Confirm the pre-press classification matches the map state via `track-presence-check`.  
- Validate the post-press track state reflects the toggle operation.  

## Constraints / Guardrails  
- Relies on `track-presence-check` for accurate relationship classification.  
- Assumes the map state is accurate and up-to-date.  
- Only evaluates the inspection pair's track; other tracks remain unchanged.  

## Output  
- **Pre-Press Classification:** Direct/Indirect/Disconnected (via `track-presence-check`).  
- **Post-Press Track State:** Updated map with the toggled track.
