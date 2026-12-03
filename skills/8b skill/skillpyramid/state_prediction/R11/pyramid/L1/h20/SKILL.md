---
name: state-prediction-r11-h20
description: |
  Skill: Button Press Effects and Track Toggling
---

### Skill: Button Press Effects and Track Toggling

**Purpose**  
Analyze button press effects on track states and classify station connectivity based on resulting track configurations.

**When to Use**  
- When evaluating the impact of a single button press on track states.  
- When determining connectivity classifications (direct, indirect, disconnected) between station pairs.  

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  
- Button press action (e.g., "K1").  

**Workflow**  
1. [reuse skill: toggle-track-between-stations | when: button press | provides: track toggle]  
2. Analyze the updated track state after the toggle.  
3. Classify connectivity between stations based on the new track configuration:  
   - **Direct**: A direct track exists between the stations.  
   - **Indirect**: Stations are connected through other stations.  
   - **Disconnected**: No route connects the stations.  

**Verification**  
- Confirm the track toggle matches the inspection_pair assignment.  
- Validate connectivity classification aligns with the updated track state.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- Connectivity classification must account for all tracks (including those not directly involved in the button press).  
- The same button always toggles the same track, regardless of prior state.  

**Output**  
- Updated track state with the toggled track's presence/absence.  
- Connectivity classification (direct, indirect, disconnected) for the inspected station pair.  

**Observation**  
The trajectory confirms that button presses toggle their assigned tracks. The third step (K3) shows an inconsistency where AE is added instead of BE, which is not part of any inspection pair. This may indicate a data entry error, as pressing K3 should only affect the BE track. However, the rule remains valid for other steps.  

**Citation**  
Trajectory ID: `H20` (steps 1, 2, 4, 5).
