---
name: state-prediction-r03-h04
description: |
  Determines connectivity classification (direct/indirect/disconnected) for inspection pairs after track toggling using reusable mechanism
---

### Skill: Track Classification via Inspection Pair Toggling  
**Purpose**  
Determines connectivity classification (direct/indirect/disconnected) for inspection pairs after applying the track toggle operation.  

**When to Use**  
- When evaluating connectivity states after a button press that toggles an inspection pair track.  
- When the classification depends on the current map state and toggle outcome.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current state of tracks in the map (presence/absence of AB, CD, BE).  

**Workflow**  
1. Identify the track assigned to the pressed button via `inspection_pairs` (e.g., K1 → AB, K2 → CD, K3 → BE).  
2. [reuse skill: track-toggle-mechanism | when: button press | provides: track presence/absence toggle]  
3. Analyze the updated map state to classify connectivity:  
   - **Direct**: The toggled track exists and is the sole connection.  
   - **Indirect**: Stations are connected through other tracks (e.g., AB via D or E).  
   - **Disconnected**: No route exists between stations.  

**Verification**  
- Confirm the toggle operation was executed via `track-toggle-mechanism`.  
- Validate classification matches the updated map state.  

**Constraints / Guardrails**  
- Relies on `track-toggle-mechanism` to ensure deterministic track modification.  
- Cannot resolve all indirect path scenarios without full map state analysis.  

**Output**  
- Connectivity classification (direct/indirect/disconnected) for the inspection pair.
