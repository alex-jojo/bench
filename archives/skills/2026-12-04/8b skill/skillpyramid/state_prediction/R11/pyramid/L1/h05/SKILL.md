---
name: state-prediction-r11-h05
description: |
  Analyzes track state changes using toggle-track-between-stations to determine connectivity classifications
---

### Skill: Analyze Track State Changes

**Purpose**  
Determine connectivity classifications (direct, indirect, disconnected) between station pairs after a button press, using the toggle-track-between-stations skill to modify track states.

**When to Use**  
- When analyzing track state transitions after a button press.  
- When assessing connectivity classifications based on inspection_pair assignments.  

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  
- Button press action (e.g., "K1", "K3").  

**Workflow**  
1. Identify the button press and its assigned station pair (e.g., K1 → AB).  
2. [reuse skill: toggle-track-between-stations | when: button press | provides: track state modification]  
3. After toggling the track, evaluate connectivity between stations:  
   - **Direct**: A direct track exists between the stations.  
   - **Indirect**: Stations are connected through other stations.  
   - **Disconnected**: No route connects the stations.  
4. Document classifications in the trajectory analysis.  

**Verification**  
- Confirm the track's presence/absence matches the toggle logic.  
- Validate connectivity classifications against the updated track state.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- Connectivity classifications must account for all tracks in the updated map.  
- The same button always toggles the same track, regardless of prior state.  

**Output**  
- Updated track state with the toggled track's presence/absence.  
- Connectivity classification (direct, indirect, disconnected) for the inspected pair.
