---
name: state-prediction-r03-h13
description: |
  Skill for evaluating button effects and connectivity classification using track toggle mechanism
---

### Skill: Button Effects and Connectivity Classification

**Purpose**  
Evaluates the impact of a button press on track connectivity, using a reusable track toggle operation to modify the map state and determine classification.

**When to Use**  
- When analyzing the effect of a button press (K1, K2, or K3) on station connectivity.  
- After the track toggle operation to classify the pair as direct, indirect, or disconnected.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current state of tracks in the map (presence/absence of AB, CD, BE).  
- The `inspection_pairs` mapping (K1: AB, K2: CD, K3: BE).  

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: button press | provides: track toggle]  
2. Evaluate connectivity classification (direct/indirect/disconnected) based on the updated map state:  
   - **Direct:** The toggled track exists and is the sole connection.  
   - **Indirect:** The pair is connected through other stations but lacks a direct track.  
   - **Disconnected:** No route connects the pair (even via other stations).  

**Verification**  
- Confirm the track's presence/absence has flipped after the button press.  
- Validate classification matches the updated map state (direct/indirect/disconnected).  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified.  
- Classification logic must account for indirect routes and map state changes.  
- Assumes the map state is fully known for accurate classification.  

**Output**  
- Updated track state after the toggle operation.  
- Classification result (direct/indirect/disconnected) based on the new map state.
