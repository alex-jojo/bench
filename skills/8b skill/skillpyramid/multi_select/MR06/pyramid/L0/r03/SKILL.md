---
name: multi-select-mr06-r03
description: |
  Skill: Device Enablement for Large In-Person Presentations
---

### Skill: Device Enablement for Large In-Person Presentations

**Supported Rules:**  
- **Projector (c)** is required for a presentation (`presentation = true`).  
- **Main lighting (a)** is required for large meetings (`large_meeting = true`).  
- **Door occupancy sign (b)** is required for large groups (`large_meeting = true`).  
- **Video conferencing terminal (d)** is **not** required when there are no remote attendees (`remote_attendees = false`).  
- **Decorative lights (y)** are **not** required for this configuration.  

**Applicability:**  
This rule set applies to scenarios where:  
- `large_meeting = true`,  
- `presentation = true`,  
- `remote_attendees = false`,  
- `training = false`,  
- `breakout_groups = false`.  

**Unresolved Cases:**  
- The **door occupancy sign (b)** was enabled and rewarded, but its necessity for a large in-person meeting is context-dependent (e.g., safety protocols or venue policy).  
- **Decorative lights (y)** were enabled but not rewarded, suggesting they are optional. However, their inclusion could depend on aesthetic preferences not captured in the attributes.  

**Evidence:**  
- **Reward 1** for enabling `c` (projector) and `a` (lighting) confirms their necessity.  
- **Reward 0** for `d` (video conferencing terminal) and `y` (decorative lights) indicates they are not required.  
- The final failure occurred because `d` and `y` were included, violating the required device list.  

**Trajectory Reference:**  
- Step 2 (enable `c`) and step 3 (enable `a`) earned rewards, validating their inclusion.  
- Step 1 (enable `d`) and step 4 (enable `y`) earned no reward, confirming their exclusion.  
- Step 6 (call `ready`) failed due to extra devices (`d`, `y`).  

**Alternative Explanations:**  
- The door occupancy sign (`b`) might be optional, but its reward suggests it is required in this policy.  
- Decorative lights (`y`) could be required in some setups, but the evidence rules this out here.
