---
name: state-prediction-r03-h09
description: |
  Classifies button-press relationships using track-toggle-mechanism for deterministic track modifications
---

### Skill: Button Effect and Relationship Classification

**Purpose**  
Classifies the relationship (direct/indirect/disconnected) between stations for inspection pairs after applying track-toggle-mechanism for button presses.

**When to Use**  
- When analyzing the effect of a button press on station relationships.  
- After applying track-toggle-mechanism to modify the track state.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current track state (presence/absence of tracks).  
- The `inspection_pairs` mapping (K1: AB, K2: CD, K3: BE).  

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: button press action | provides: deterministic track toggle]  
   - Toggle the track between the button's assigned pair (AB, CD, or BE).  
   - Leave all other tracks unaffected.  
2. Evaluate the updated track state to classify the relationship:  
   - **Direct:** Track exists directly between the pair.  
   - **Indirect:** No direct track, but connected through other stations.  
   - **Disconnected:** No route exists between the pair.  

**Verification**  
- Confirm the track's presence/absence has flipped after the button press.  
- Validate the relationship classification matches the updated map state.  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified.  
- Classification logic must operate on the updated track state.  
- Does not handle indirect path calculations internally; relies on external logic.  

**Output**  
- Updated track state after toggle.  
- Relationship classification (direct/indirect/disconnected) for the inspection pair.
