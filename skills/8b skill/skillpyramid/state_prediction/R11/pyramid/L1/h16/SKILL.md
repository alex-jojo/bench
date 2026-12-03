---
name: state-prediction-r11-h16
description: |
  Predicts track map state after button press by delegating track toggling to a shared skill
---

### Skill: Button Press Effects and Track Toggling

**Purpose**  
Predicts the resulting track map state after a single button press by delegating track modification to a reusable toggle operation.

**When to Use**  
- When analyzing the effect of a single button press on the track map.  
- The inspection_pair defines the track to toggle, and the action budget allows one modification.  

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  
- Button press action (e.g., "K1", "K2", "K3").  

**Workflow**  
1. Identify the button press and its assigned station pair (e.g., K1 → AB).  
2. [reuse skill: toggle-track-between-stations | when: button press with inspection_pair | provides: track toggle]  
3. Record the updated track state after the toggle operation.  
4. Analyze connectivity between stations based on the modified track map.  

**Verification**  
- Confirm the track's presence/absence matches the toggle logic.  
- Ensure no other tracks are modified.  
- Validate connectivity analysis aligns with the updated track state.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- The toggle behavior is deterministic and does not depend on other tracks.  
- The same button always toggles the same track, regardless of prior state.  

**Output**  
- Updated track state with the toggled track's presence/absence.  
- Connectivity classification (direct, indirect, disconnected) for inspected station pairs.
