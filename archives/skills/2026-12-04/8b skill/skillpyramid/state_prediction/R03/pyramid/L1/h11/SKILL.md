---
name: state-prediction-r03-h11
description: |
  Evaluates connectivity classification after applying track-toggle-mechanism for button presses
---

### Skill: Button Toggle and Connectivity Classification  
**Purpose**  
Determines the connectivity state (direct/indirect/disconnected) of a station pair after applying the track-toggle-mechanism for a button press.  

**When to Use**  
- When evaluating the connectivity classification of a station pair **after** a button press.  
- When the map state depends on toggling a track via `inspection_pairs`.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current state of tracks in the map (e.g., presence/absence of AB, CD, BE).  

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: button press | provides: track toggle]  
2. Analyze the updated map state to classify the pair as:  
   - **Direct:** The pair’s track is present.  
   - **Indirect:** The pair is connected via other tracks.  
   - **Disconnected:** No path exists between the pair.  

**Verification**  
- Confirm the track's presence/absence has flipped after the button press.  
- Ensure no unintended changes to tracks outside the `inspection_pairs`.  
- Validate classification logic matches the updated map state.  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified via the `track-toggle-mechanism`.  
- Classification logic must operate on the state **after** the toggle.  
- Does not account for indirect paths during toggle execution; assumes the map state is fully known.  

**Output**  
- The classification of the pair (direct/indirect/disconnected) based on the updated map state.
