---
name: state-prediction-r07-h16
description: |
  Skill: Button Press Effects and Pre-Press Relationships with reused toggle logic
---

### Skill: Button Press Effects and Pre-Press Relationships  
**Supported Rules**:  
- **K1 (AB)**: Toggles the AB track.  
- **K2 (CD)**: Toggles the CD track.  
- **K3 (BE)**: Toggles the BE track.  

**Applicability**:  
- Pressing a button adds its inspection pair track if absent, or removes it if present.  
- The pre-press relationship (presence/absence) of the inspection pair determines the edit.  

**Observations from Trajectory H16**:  
- **K2 (CD)**:  
  - Step 1: CD was **present** (initial tracks), so pressing K2 **removed** it.  
  - Step 5: CD was **absent**, so pressing K2 **added** it.  
- **K1 (AB)**:  
  - Step 2: AB was **absent**, so pressing K1 **added** it.  
  - Step 4: AB was **present**, so pressing K1 **removed** it.  
- **K3 (BE)**:  
  - Step 3: BE was **absent**, so pressing K3 **added** it.  

**Unresolved Cases**:  
- If the inspection pair track is not part of the map, the button press would **add** it.  
- If the map has multiple tracks, the button press affects only the inspection pair track.  

**Workflow**:  
[reuse skill: toggle-inspection-pair-track | when: button press and inspection pair known | provides: track toggle]  

**Verification**:  
- Confirm that the track between the inspection pair stations is present or absent based on the toggle action.  
- Ensure no other tracks are modified outside the inspection pair.  

**Constraints / Guardrails**:  
- Only affects the track directly specified by the inspection pair.  
- Does not handle indirect connections or other track modifications beyond the inspection pair.  

**Output**:  
The updated map state with the toggled track between the inspection pair stations.
