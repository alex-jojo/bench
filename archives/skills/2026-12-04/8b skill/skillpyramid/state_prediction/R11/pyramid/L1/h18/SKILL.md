---
name: state-prediction-r11-h18
description: |
  Analyzes track toggle effects and classifies station connectivity based on inspection_pairs
---

### Skill: Track Toggle Effects and Connectivity Classification

**Purpose**  
Analyzes how toggling tracks between stations affects connectivity classifications (direct, indirect, disconnected).

**When to Use**  
- When evaluating the impact of button presses on station connectivity.  
- When determining whether stations are directly connected, indirectly connected, or disconnected.  

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  
- Button press action (e.g., "K3" to toggle BE).  

**Workflow**  
1. [reuse skill: toggle-track-between-stations | when: button press detected | provides: track toggle]  
2. After toggling the inspection_pair track, assess connectivity between all station pairs.  
3. Classify relationships as:  
   - **Direct**: A track directly connects the stations.  
   - **Indirect**: Stations are connected via other stations.  
   - **Disconnected**: No route exists between stations.  

**Verification**  
- Confirm the toggle operation matches the inspection_pair definition.  
- Validate connectivity classifications against the updated track state.  

**Constraints / Guardrails**  
- Only the inspection_pair track is modified; other tracks remain unchanged.  
- Connectivity classifications must account for all possible routes.  
- Button presses always toggle the same track for the same inspection_pair.  

**Output**  
- Updated track state with the toggled track's presence/absence.  
- Classification of station relationships (direct, indirect, disconnected).
