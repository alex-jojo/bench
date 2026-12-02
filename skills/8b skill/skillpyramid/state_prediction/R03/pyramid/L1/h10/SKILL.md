---
name: state-prediction-r03-h10
description: |
  Skill: Track Relationship Classification Based on Inspection Pairs
---

### Skill: Track Relationship Classification Based on Inspection Pairs

**Purpose**  
Classifies the relationship between stations in an inspection pair as direct, indirect, or disconnected based on track states and connectivity.

**When to Use**  
- When evaluating the relationship between stations in an inspection pair (e.g., K1: AB, K2: CD, K3: BE) after a button press.  
- When determining if a track toggle affects connectivity classifications.  

**Inputs / Expected Context**  
- The inspection pair (e.g., AB, CD, BE) from `inspection_pairs`.  
- The current track state (presence/absence of tracks).  
- The button press action (K1, K2, or K3) to determine which track to toggle.  

**Workflow**  
[reuse skill: track-toggle-mechanism | when: button press | provides: track presence/absence toggle]  
1. Identify the track assigned to the pressed button via `inspection_pairs` (e.g., K1 → AB, K2 → CD, K3 → BE).  
2. Toggle the presence of the track using the `track-toggle-mechanism` skill.  
3. Check the updated track state to determine classification:  
   - If the track exists → direct connection  
   - If the track is absent but stations are connected via other tracks → indirect connection  
   - If no routes exist → disconnected  
4. Verify the classification against the updated map state.  

**Verification**  
- Confirm the track's presence/absence has flipped after the button press.  
- Validate that the classification aligns with the updated connectivity state.  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified.  
- The toggle is deterministic: presence → absence, absence → presence.  
- Assumes the map state is fully known and does not account for indirect path logic internally.  

**Output**  
- The classification of the pair (direct/indirect/disconnected) based on the updated track state.
