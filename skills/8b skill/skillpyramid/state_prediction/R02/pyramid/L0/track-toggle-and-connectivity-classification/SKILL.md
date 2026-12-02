---
name: track-toggle-and-connectivity-classification
description: |
  Toggles tracks between inspection pairs and classifies station relationships (direct/indirect/disconnected) based on pre-press connectivity
---

### Skill: Track Toggle and Connectivity Classification

**Purpose**  
Toggles a track between stations in `inspection_pairs` and classifies their relationship (direct, indirect, disconnected) based on pre-press connectivity. Handles track modification and classification logic as a canonical reusable operation.

**When to Use**  
- When a button press action is applied to an inspection pair (e.g., K1: AB, K2: CD, K3: BE).  
- To determine the relationship state before the toggle operation.  

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB", "K2": "CD", "K3": "BE"}).  
- `current_tracks`: Set of existing tracks (e.g., {"AD", "AE", "BC", "DE"}).  
- `button`: The button pressed (e.g., "K1", "K2", "K3").  

**Workflow**  
1. **Toggle Track**:  
   - If the track between the inspection pair exists, remove it.  
   - If absent, add it.  
2. **Classify Relationship**:  
   - **Direct**: Track exists between the pair.  
   - **Indirect**: No direct track, but a path exists via other tracks (detected via BFS/DFS).  
   - **Disconnected**: No direct or indirect path exists.  
3. **Validation**:  
   - Confirm the track's presence/absence matches the toggle logic.  
   - Validate classification via BFS/DFS for indirect paths.  

**Verification**  
- Confirm the track's presence/absence after toggling.  
- Validate classification result against pre-press map state (via BFS/DFS).  

**Constraints / Guardrails**  
- Only modifies the track specified in `inspection_pairs`.  
- Classification depends solely on the map state **before** the toggle.  
- Assumes undirected, unique tracks (no parallel connections).  
- Does not handle trajectory inconsistencies or goal achievement ambiguities.  

**Output**  
- Updated track state (added/removed).  
- Classification result: "direct", "indirect", or "disconnected".  
- Predicted complete track map after the button press (for state prediction workflows).
