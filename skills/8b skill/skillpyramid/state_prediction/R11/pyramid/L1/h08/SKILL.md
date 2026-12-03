---
name: state-prediction-r11-h08
description: |
  Predicts track state changes after a single button press by reusing a standardized toggle operation
---

### Skill: Button Press Track Toggle Prediction

**Purpose**  
Predicts how the track map changes after a single button press by reusing a standardized toggle operation for inspection pair tracks.

**When to Use**  
- When analyzing the effect of a single button press on track connectivity.  
- When the button's inspection_pair defines the track to toggle.  

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  

**Workflow**  
1. Identify the button press and its assigned station pair (e.g., K1 → AB).  
[reuse skill: toggle-track-between-stations | when: button press | provides: track toggle]  
2. Analyze the updated track state to classify station pairs as direct, indirect, or disconnected.  

**Verification**  
- Confirm the track's presence/absence matches the toggle logic.  
- Ensure no other tracks are modified.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- The toggle behavior is deterministic and does not depend on other tracks.  
- The same button always toggles the same track, regardless of prior state.  

**Unresolved Cases**  
- **Data inconsistencies**: The trajectory's first step shows CE being removed after pressing `K3` (BE), which is unrelated to the button's assigned pair. This could indicate a data error or unobserved side effects, but the rule remains valid for the observed cases.  
- **Indirect connections**: The classification of station pairs (direct/indirect/disconnected) depends on the current map state, which requires analyzing the full track set.  

**Evidence**  
- **Trajectory H08**: Steps 2 and 7 demonstrate `K3` toggling BE, and `K1` toggling AB.  
- **Terminal reward 0**: The failure to reach the goal within the budget does not invalidate the button's toggle rule, as the steps themselves are consistent with the rule.

**Output**  
- Updated track state with the toggled track's presence/absence.  
- No changes to tracks outside the inspection_pair assignment.
