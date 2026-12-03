---
name: state-prediction-r11-h01
description: |
  Predicts track map state after button press using track toggle logic
---

### Skill: Button Press Effects and Track Connectivity

**Purpose**  
Predicts the resulting track map state after a single button press by applying the toggle-track-between-stations skill to modify the specified inspection_pair track.

**When to Use**  
- When analyzing the effect of a single button press on track connectivity.  
- The action is deterministic and applies only to the track specified in `inspection_pairs`.

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  

**Workflow**  
1. Identify the button press and its assigned station pair (e.g., K1 → AB).  
2. [reuse skill: toggle-track-between-stations | when: button press | provides: track toggle]  
3. Classify the connection type (direct, indirect, disconnected) based on the updated track state.  

**Verification**  
- Confirm the track's presence/absence matches the toggle logic.  
- Ensure no other tracks are modified.  
- Validate classification aligns with updated connectivity.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- The toggle behavior is deterministic and does not depend on other tracks.  
- The same button always toggles the same track, regardless of prior state.  

**Output**  
- Updated track state with the toggled track's presence/absence.  
- Connection classification (direct, indirect, disconnected) for the assigned pair.
