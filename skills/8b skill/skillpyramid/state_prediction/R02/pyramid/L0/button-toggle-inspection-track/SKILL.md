---
name: button-toggle-inspection-track
description: |
  Toggles the track between inspection pair stations based on pre-press connectivity
---

### Skill: Button Toggle Inspection Track

**Purpose**  
Modifies the track between inspection pair stations by toggling its presence. Classifies pre-press relationships as direct (track exists), disconnected (track absent and no alternate route), or indirect (track absent but alternate route exists).

**When to Use**  
- When a button press is applied to a station pair (AB, CD, BE)  
- To determine the effect of the press on track presence and station connectivity  

**Inputs / Expected Context**  
- Current track map state  
- Inspection pair assigned to the button (AB, CD, BE)  
- Pre-press relationship classification (direct, disconnected, indirect)  

**Workflow**  
1. **Identify Inspection Pair**: Determine the station pair (AB, CD, BE) associated with the button.  
2. **Check Track Presence**:  
   - If the track exists → **Direct** relationship. Pressing the button **removes** the track.  
   - If the track does not exist:  
     - If no alternate route connects the stations → **Disconnected**. Pressing the button **adds** the track.  
     - If an alternate route exists → **Indirect**. Pressing the button **adds** the track.  
3. **Update Track Map**: Toggle the presence of the inspection pair track.  
4. **Classify Post-Press Relationship**:  
   - Direct: Track exists  
   - Disconnected: Track absent and no alternate route  
   - Indirect: Track absent but alternate route exists  

**Verification**  
- Confirm track presence/absence matches the toggle logic  
- Validate relationship classification against the current map state  
- Ensure no unintended edits to non-inspection pair tracks  

**Constraints / Guardrails**  
- Only modifies the inspection pair track (AB, CD, BE)  
- Assumes the same button always toggles the same track  
- Does not account for unobserved interactions with non-inspection pair tracks  

**Output**  
- Updated track map with the inspection pair track toggled  
- Pre-press relationship classification (direct, disconnected, indirect)  
- Post-press relationship classification (direct, disconnected, indirect)
