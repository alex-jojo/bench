---
name: state-prediction-r03-h07
description: |
  Evaluates track relationships using track toggle mechanism for button presses
---

### Skill: Button Effects and Track Relationships with Track Toggle Reuse

**Purpose**  
Evaluates the relationship (direct/indirect/disconnected) between station pairs after applying track toggle operations from button presses.

**When to Use**  
- When analyzing track connectivity after a button press (K1, K2, or K3) modifies the map state.  
- Before determining the classification of station pairs based on updated track configurations.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current state of tracks in the map (presence/absence of AB, CD, BE).  
- The `inspection_pairs` mapping (K1→AB, K2→CD, K3→BE).  

**Workflow**  
1. **Trigger Track Toggle:**  
   - For K1: [reuse skill: track-toggle-mechanism | when: K1 pressed | provides: AB track toggle]  
   - For K2: [reuse skill: track-toggle-mechanism | when: K2 pressed | provides: CD track toggle]  
   - For K3: [reuse skill: track-toggle-mechanism | when: K3 pressed | provides: BE track toggle]  

2. **Evaluate Connectivity:**  
   - After the toggle operation, determine the relationship (direct/indirect/disconnected) between the pair based on the updated track state.  

**Verification**  
- Confirm the track toggle operation was applied correctly (presence/absence flipped).  
- Validate the classification logic matches the updated map state.  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified.  
- Assumes the map state is fully known and consistent with `inspection_pairs`.  
- Does not resolve unresolved cases (e.g., K1's AB toggle inconsistency, K3's BE removal behavior).  

**Output**  
- The updated track state after the toggle.  
- The classification of the station pair (direct/indirect/disconnected) based on the new state.
