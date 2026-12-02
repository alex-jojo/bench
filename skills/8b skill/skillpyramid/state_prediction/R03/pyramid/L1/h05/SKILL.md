---
name: state-prediction-r03-h05
description: |
  Evaluates track connectivity classification using track toggle mechanism
---

### Skill: Button Press Connectivity Evaluation

**Purpose**  
Determines connectivity classification (direct/indirect/disconnected) between inspection pairs after applying track toggle operations.

**When to Use**  
- After a button press action (K1, K2, or K3) to assess resulting connectivity between the pair in `inspection_pairs`.  
- When evaluating track relationships based on updated map state.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current state of tracks in the map (presence/absence of AB, CD, BE).  

**Workflow**  
1. Identify the button press action (K1, K2, or K3) and its assigned track via `inspection_pairs` (e.g., K1 → AB, K2 → CD, K3 → BE).  
2. [reuse skill: track-toggle-mechanism | when: track toggle operation | provides: updated track state]  
3. Evaluate connectivity classification (direct/indirect/disconnected) based on the updated map state.  

**Verification**  
- Confirm the track's presence/absence has flipped after the button press via `track-toggle-mechanism`.  
- Ensure no unintended changes to tracks outside the `inspection_pairs`.  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified via `track-toggle-mechanism`.  
- The toggle is deterministic: presence → absence, absence → presence.  
- Relies on `track-toggle-mechanism` to ensure track state consistency.  

**Output**  
- The classification of the pair (direct/indirect/disconnected) based on the updated track state.
