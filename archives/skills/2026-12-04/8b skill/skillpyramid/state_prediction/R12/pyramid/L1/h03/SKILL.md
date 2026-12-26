---
name: state-prediction-r12-h03
description: |
  Predicts track state changes and station relationships using a reusable relationship checker
---

### Skill: State Prediction Rule 12-H03

**Purpose**  
Predict track state transitions and station relationships after a button press by toggling tracks based on inspection pairs and evaluating connectivity with the track-relationship-checker.

**When to Use**  
- When predicting the outcome of a single button press in the instance  
- When tracking how track additions/removals affect station relationships  

**Inputs / Expected Context**  
- Current map state (set of existing tracks)  
- Inspection pair (e.g., "AB", "CD", "BE")  
- Button action (e.g., "K1", "K2", "K3")  

**Workflow**  
1. **Pre-Press Check**: [reuse skill: track-relationship-checker | when: assessing station connectivity | provides: direct/indirect/disconnected classification] to determine the current relationship between the inspection_pair.  
2. **Toggle Track**: Press the button to toggle the track's presence (add if absent, remove if present).  
3. **Post-Press Check**: Re-evaluate the relationship using [reuse skill: track-relationship-checker | when: assessing station connectivity | provides: direct/indirect/disconnected classification] to confirm the new state.  

**Verification**  
- Confirm the classification matches the updated map state and inspection pair.  
- Validate that indirect paths are evaluated through all possible intermediate stations.  

**Constraints / Guardrails**  
- Assumes tracks are undirected (AB = BA).  
- Requires accurate map state for reliable classification.  
- Does not account for button press effects—only evaluates the current map state.  

**Output**  
- Predicted track state after button press  
- Updated station relationship classification (direct/indirect/disconnected)
