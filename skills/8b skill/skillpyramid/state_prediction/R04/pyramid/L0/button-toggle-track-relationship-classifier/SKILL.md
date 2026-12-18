---
name: button-toggle-track-relationship-classifier
description: |
  Classifies pre-press relationship (direct, indirect, disconnected) for inspection pair tracks and toggles their presence
---

### Skill: Button Toggle Track with Relationship Classification

**Purpose**  
Toggle the track corresponding to a button's inspection pair (AB/CD/BE) and determine the pre-press relationship (direct, indirect, disconnected) based on track existence and connectivity.

**When to Use**  
- A button (K1, K2, K3) is pressed to toggle its inspection pair track (AB, CD, BE).  
- The pre-press relationship between the inspection pair stations needs classification.  

**Inputs / Expected Context**  
- Current track map state (presence/absence of tracks).  
- Inspection pair assigned to the pressed button (AB, CD, BE).  

**Workflow**  
1. **Check Track Presence:**  
   - If the inspection pair's track exists, the pre-press relationship is **direct**.  
   - If the track is absent, determine connectivity:  
     - **Indirect:** Stations are connected through other tracks.  
     - **Disconnected:** No route exists between stations.  
2. **Toggle Track:**  
   - Add the track if absent (changing relationship to **direct**).  
   - Remove the track if present (changing relationship to **indirect** or **disconnected**).  
3. **Post-Press Relationship:**  
   - The new relationship depends on the updated track state and connectivity.  

**Verification**  
- Confirm the track's presence/absence matches the toggle action.  
- Validate the pre-press relationship classification against the current track map.  

**Constraints / Guardrails**  
- Only toggles the inspection pair's track; does not affect other tracks.  
- Relationship classification assumes the track map is static during classification.  
- **Disconnected** cases are theoretical; no observed examples in trajectories.  

**Output**  
- Updated track map with the toggled inspection pair track.  
- Pre-press relationship classification (direct, indirect, disconnected).
