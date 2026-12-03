---
name: track-toggle-classification
description: |
  Determines the relationship (direct, indirect, disconnected) between stations before a button press, based on track toggling rules and pre-press map state.
---

### Skill: Track Toggle Classification

**Purpose**  
Classify the relationship between stations in an inspection pair (direct, indirect, disconnected) before a button press, based on the current track map and toggle rules.

**When to Use**  
- When analyzing the state of a track map before pressing a button assigned to an inspection pair (e.g., K1: AB, K2: CD, K3: BE).  
- When determining how a button press will affect connectivity based on pre-press track presence and indirect paths.

**Inputs / Expected Context**  
- Current track map (e.g., `["AD", "BC"]`).  
- Inspection pair assigned to the button (e.g., `K1: AB`).  
- Pre-press state of the track for the inspection pair (present/absent).  

**Workflow**  
1. **Identify the inspection pair** (e.g., `AB` for K1).  
2. **Check the pre-press state** of the track between the pair:  
   - **Direct**: Track exists (e.g., `AB` is present).  
   - **Indirect**: Track is absent but stations are connected via other tracks (e.g., `AB` is absent, but `AD` and `DB` exist).  
   - **Disconnected**: Track is absent and no indirect path exists (e.g., `AB` is absent, and no other tracks connect A and B).  
3. **Apply toggle rule**: Pressing the button will add/remove the track, altering connectivity.  

**Verification**  
- Confirm the classification matches the pre-press map state.  
- Validate that the toggle action (add/remove) aligns with the inspection pair’s track.  

**Constraints / Guardrails**  
- Only the track for the inspection pair is toggled; other tracks remain unchanged.  
- Indirect paths are determined by the presence of other tracks in the map.  
- The classification is based solely on the pre-press state, not the post-press outcome.  

**Output**  
- **Direct**: Track exists between the pair.  
- **Indirect**: No direct track, but stations are connected via other tracks.  
- **Disconnected**: No track or indirect path exists between the pair.
