---
name: track-toggle-mechanism
description: |
  Toggles the track between the assigned pair of stations, affecting connectivity based on current map state
---

### Skill: Track Toggle Mechanism

**Purpose**  
Provides the atomic operation of toggling a track between stations assigned to a button press, per `inspection_pairs`.

**When to Use**  
- When a button (K1, K2, or K3) is pressed, to modify the track between its assigned pair (AB, CD, or BE).  
- Before evaluating connectivity classification (direct/indirect/disconnected) for the pair.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current state of tracks in the map (e.g., presence/absence of AB, CD, BE).  

**Workflow**  
1. Identify the track assigned to the pressed button via `inspection_pairs` (e.g., K1 → AB, K2 → CD, K3 → BE).  
2. Toggle the presence of the track:  
   - If the track exists, remove it.  
   - If the track does not exist, add it.  
3. Leave all other tracks unaffected.  

**Verification**  
- Confirm the track's presence/absence has flipped after the button press.  
- Ensure no unintended changes to tracks outside the `inspection_pairs`.  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified.  
- The toggle is deterministic: presence → absence, absence → presence.  
- Does not account for indirect paths or classification logic; assumes the map state is fully known.  

**Output**  
- The updated track state after the toggle operation.  
- The classification of the pair (direct/indirect/disconnected) is determined by external logic based on this updated state.

[reuse skill: track-toggle-mechanism | when: track toggle operation | provides: atomic track toggle]
