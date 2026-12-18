---
name: multi-select-mr11-r09
description: |
  Skill: Device Setup for Training with Remote Attendees and Presentation using attribute-based enablement
---

### Skill: Device Setup for Training with Remote Attendees and Presentation  
**Supported Rules:**  
- **Training (e)** is always required.  
- **Presentation (c)** and **remote_attendees (d)** are required when their attributes are true.  
- **Main lighting (a)** and **door occupancy sign (b)** are enabled when **large_meeting** is true, as handled by the attribute-based enablement system.  

**Excluded Alternatives:**  
- **Shared whiteboard link (f)** is not required here, as `breakout_groups` is false and the task succeeded without it.  

**Unresolved Cases:**  
- The role of **door occupancy sign (b)** remains ambiguous. While enabled in this instance, its requirement is not explicitly tied to any attribute (e.g., `training`, `remote_attendees`).  

**Evidence:**  
- Trajectory `R09` includes `a`, `d`, `c`, and `b` in the final on-list, with rewards for each step. The `ready()` call succeeded, confirming these devices as required.  
- **Shared whiteboard link (f)** was not enabled, and the task succeeded, ruling it out for this case.  

**Applicability:**  
This rule applies to training sessions with `presentation` and `remote_attendees` set to true. It does not establish a universal "always" or "never" rule for other scenarios.

## Workflow
[reuse skill: device-enablement-by-attribute | when: training = true and presentation = true and remote_attendees = true | provides: attribute-driven device activation]

1. **Trigger:** Activate when `training = true`, `presentation = true`, and `remote_attendees = true`.  
2. **Delegate:** Use `device-enablement-by-attribute` to handle device activation based on attributes.  
3. **Verification:** Confirm devices are enabled exactly when their corresponding attributes are true.  

## Constraints / Guardrails
- Relies on `device-enablement-by-attribute` for attribute-to-device mapping.  
- Assumes `large_meeting` and other attributes are resolved in the context.  
- Fails if attributes are undefined or conflicting.
