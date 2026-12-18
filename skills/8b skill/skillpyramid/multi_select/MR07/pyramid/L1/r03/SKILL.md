---
name: multi-select-mr07-r03
description: |
  Skill: Device Enablement for Training with Presentation in Small In-Person Group using attribute-to-device-mappings
---

### Skill: Device Enablement for Training with Presentation in Small In-Person Group

**Supported Rules:**  
[reuse skill: attribute-to-device-mappings | when: training = true or presentation = true | provides: device enablement based on meeting attributes]

**Applicability:**  
- **Training (`training = true`)** and **presentation (`presentation = true`)** trigger the attribute-to-device-mappings skill to enable `c` (Projector) and `e` (Lectern amplification).  
- **In-person attendance (`remote_attendees = false`)** excludes `d` (Video conferencing terminal) from consideration.  
- **Small group (`large_meeting = false`)** does not require additional devices beyond those mapped by `training` and `presentation`.  

**Unresolved Alternatives:**  
- **`a` (Main lighting)** and **`f` (Shared whiteboard link)** are not required in this scenario, as `large_meeting = false` and `breakout_groups = false` do not activate their mappings.  

**Evidence:**  
- The attribute-to-device-mappings skill enables `c` and `e` for training and presentations, aligning with the original rule set.  
- `d` is excluded by `remote_attendees = false`, and `a`/`f` are not required due to group size and breakout status.  

**Conclusion:**  
The devices `c` (Projector) and `e` (Lectern amplification) are definitively required via the shared mapping logic. Other devices are excluded by attribute values or scenario constraints.
