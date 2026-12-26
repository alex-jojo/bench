---
name: toggle-track-between-stations
description: |
  Toggles the presence of a track between two stations based on inspection_pair assignments
---

### Skill: Toggle Track Between Stations

**Purpose**  
Modify the track state between two stations by adding it if absent or removing it if present, based on the inspection_pair assignment.

**When to Use**  
- When a button press is executed, and the inspection_pair defines the track to toggle.  
- The action is deterministic and applies only to the track specified in `inspection_pairs`.

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  

**Workflow**  
1. [reuse skill: toggle-track-between-stations | when: button press detected | provides: track toggle]  
2. Identify the button press and its assigned station pair (e.g., K1 → AB).  
3. Check if the track between the pair exists in the current map.  
4. Toggle the track:  
   - If present, remove it.  
   - If absent, add it.  
5. Leave all other tracks unchanged.  

**Verification**  
- Confirm the track's presence/absence matches the toggle logic.  
- Ensure no other tracks are modified.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- The toggle behavior is deterministic and does not depend on other tracks.  
- The same button always toggles the same track, regardless of prior state.  

**Output**  
- Updated track state with the toggled track's presence/absence.  
- No changes to tracks outside the inspection_pair assignment.
