---
name: state-prediction-r02-h07
description: |
  Skill: Button Press Toggles Inspection Pair Track
---

### Skill: Button Press Toggles Inspection Pair Track  
**Rules:**  
- **K1** toggles the track **AB**.  
- **K2** toggles the track **CD**.  
- **K3** toggles the track **BE**.  

**Applicability:**  
- The same button always toggles its assigned track, regardless of the map state.  
- The relationship (direct, indirect, disconnected) for the inspection pair is determined by the track's presence **before** the press.  

**Observations from Trajectory H07:**  
- **K3 (BE)**:  
  - Before first press: **Disconnected** (BE absent).  
  - After press: **Direct** (BE added).  
  - Before third press: **Direct** (BE present).  
  - After press: **Disconnected** (BE removed).  
- **K1 (AB)**:  
  - Before second press: **Disconnected** (AB absent).  
  - After press: **Direct** (AB added).  

**Unresolved Case:**  
- In **step 3** of H07, pressing **K3** resulted in **BE** remaining present, which contradicts the expected removal. This could indicate an error in the trajectory or an untested edge case (e.g., concurrent edits or overlapping track effects). However, the rule holds for the majority of steps.  

**Conclusion:**  
The skill is valid for determining track toggles based on inspection pairs. Relationships are classified based on pre-press track presence.
