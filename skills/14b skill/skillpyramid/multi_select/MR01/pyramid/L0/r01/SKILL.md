---
name: multi-select-mr01-r01
description: |
  Provisional Skill for Device Configuration
---

### Provisional Skill for Device Configuration

**Supported Rules:**  
When **presentation**, **remote_attendees**, **training**, and **breakout_groups** are all true (and **large_meeting** is false), the required devices include:  
- `a` (Main lighting)  
- `b` (Door occupancy sign)  
- `c` (Projector)  
- `d` (Video conferencing terminal)  
- `e` (Lectern amplification)  
- `f` (Shared whiteboard link)  

**Applicability:**  
This configuration was confirmed in trajectory **R01**, where the initial request matched the above conditions. The successful outcome (`task_success: true`) indicates these devices were necessary for the room to be ready under these attributes.

**Unresolved Alternatives:**  
- The evidence does not rule out scenarios where **some devices** (e.g., `a` or `b`) might be optional in similar cases.  
- The policy allows for variations in device requirements, so this rule applies **only to the observed conditions** in **R01**.  

**Citations:**  
- Trajectory **R01** enabled devices `a`, `b`, `c`, `d`, `e`, and `f` under the stated conditions.  
- The final `ready()` call confirmed the on-list matched the required set.  

**Note:** A single example cannot establish universal rules. This skill reflects the observed necessity of these devices in this specific case.
