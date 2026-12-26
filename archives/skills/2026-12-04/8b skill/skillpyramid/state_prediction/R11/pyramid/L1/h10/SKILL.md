---
name: state-prediction-r11-h10
description: |
  Determines the relationship (direct, indirect, disconnected) between assigned stations before a button press
---

### Skill: Determine Station Relationship Before Button Press

**Purpose**  
Classify the connectivity between assigned stations as direct, indirect, or disconnected based on track states before a button press.

**When to Use**  
- When analyzing station relationships prior to executing a button press.  
- The inspection_pair defines the track to toggle, and the current track state determines connectivity.

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  

**Workflow**  
1. [reuse skill: toggle-track-between-stations | when: button is pressed | provides: toggle track between stations]  
2. Simulate the button press to update the track state.  
3. Assess connectivity:  
   - **Direct**: Track exists (e.g., `K1: AB` pressed when `AB` is present).  
   - **Indirect**: Stations connected via other tracks (e.g., `K3: BE` pressed when `BE` is absent but `A` connects `B` to `E` via `AB` and `AE`).  
   - **Disconnected**: No path exists (e.g., `K1: AB` pressed when `AB` is absent and no alternative routes connect `A` and `B`).  

**Verification**  
- Confirm the relationship matches the track state and connectivity rules.  
- Ensure no unintended track modifications occur.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- Classification logic must prioritize direct tracks over indirect paths.  
- Disconnected states require no alternate routes.  

**Output**  
- Classification result: "direct", "indirect", or "disconnected".  
- Updated track state after simulating the button press.
