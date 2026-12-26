---
name: state-prediction-r11-h17
description: |
  Predicts track map state after one button press using track toggle operation
---

### Skill: Button Press Toggles Track Presence  
**Purpose**  
Predicts the resulting track map state after a single button press by applying the toggle-track-between-stations operation defined in inspection_pairs.

**When to Use**  
- When analyzing the effect of a single button press on track connectivity.  
- When the inspection_pairs mapping defines the track to toggle.  

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  

**Workflow**  
1. [reuse skill: toggle-track-between-stations | when: button press | provides: track toggle]  
2. Analyze the resulting track state to determine connectivity classification (direct, indirect, disconnected).  
3. Compare against goal states (BC, BD, BE, CD) to evaluate success within action budget.  

**Verification**  
- Confirm the track state matches the toggle logic.  
- Validate connectivity classification against expected outcomes.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- The toggle behavior is deterministic and does not depend on other tracks.  
- The same button always toggles the same track, regardless of prior state.  

**Output**  
- Updated track state with the toggled track's presence/absence.  
- Connectivity classification result (direct, indirect, disconnected).  
- Success/failure status based on goal state achievement.
