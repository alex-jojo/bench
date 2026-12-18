---
name: multi-select-mr03-r15
description: |
  Provisional Skill: Device Requirements for Presentations and Remote Attendees with Reuse
---

### Provisional Skill: Device Requirements for Presentations and Remote Attendees with Reuse

**Supported Rules**  
[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: presentation = true and remote_attendees = true | provides: conditional device enablement]

**Observations**  
The trajectory R15 shows that enabling devices `a`, `b`, `c`, and `d` under the conditions **presentation = true**, **remote_attendees = true**, **training = false**, **large_meeting = false**, and **breakout_groups = false** resulted in a successful outcome (`task_success = true`). This establishes that these devices are required for the given combination of attributes.  

**Evidence Rules Out**  
- **Training (training = false)** does not affect the device requirements in this case, as the trajectory did not include training-related devices (e.g., `e`, `f`).  
- **Breakout groups (breakout_groups = false)** does not impact the setup, as the devices enabled align with a single-group configuration.  

**Applicability**  
This skill applies to cases where **presentation = true** and **remote_attendees = true**, with **training = false**, **large_meeting = false**, and **breakout_groups = false**. It delegates device requirements to the reusable `device-requirements-based-on-attribute-specific-triggers` skill, ensuring consistency with attribute-specific triggers.  

**Citations**  
- Trajectory R15: Enabled `a`, `b`, `c`, `d` under the specified conditions, leading to `task_success = true`.  
- Policy: Devices are required based on up to two attributes, aligning with the observed device-enabling logic.
