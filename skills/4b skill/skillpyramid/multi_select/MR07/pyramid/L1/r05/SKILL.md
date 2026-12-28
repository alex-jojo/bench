---
name: multi-select-mr07-r05
description: |
  **Provisional Skill:**
---

For a training session with a large group and remote attendees (no presentation, no breakout groups), the required devices are **Main lighting (a)**, **Door occupancy sign (b)**, **Video conferencing terminal (d)**, and **Lectern amplification (e)**.  

**Evidence:**  
- **Included (supported):**  
  - `large_meeting` and `remote_attendees` are true, necessitating video conferencing (d) and lighting (a).  
  - `training` is true, requiring amplification (e) for a large group.  
  - `breakout_groups` is false, so no additional group-specific devices.  
  - `presentation` is false, ruling out projectors (c) or whiteboards (f).  

- **Excluded (ruled out):**  
  - Projector (c) and whiteboard (f) are unnecessary due to no presentation.  
  - Decorative lights (y) and background music (x) are irrelevant to the task.  

**Unresolved Alternatives:**  
- **Untested possibility:** Could a whiteboard (f) be required for note-taking during training? The evidence does not confirm this, as the final on-list excludes it.  
- **Alternative explanation:** The door occupancy sign (b) may be required for remote attendees, but its necessity is not explicitly tied to the attributes.  

**Applicability:**  
This skill applies to training sessions with large groups and remote attendees where no presentation is planned. The fixed setup policy aligns with the enabled devices (a, b, d, e) and excludes unrelated equipment.

# Enable Devices Based on Attributes

## Purpose
This skill enables room devices based on the booking attributes and venue policy, ensuring only required devices are active.

## When to Use
- When attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined
- When a fixed setup policy applies for always-required devices

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
1. [reuse skill: enable-devices-based-on-attributes | when: attributes are defined | provides: enabling devices based on attributes]
2. Apply fixed setup policy for untested devices (e.g., b)

## Verification
- Confirm on-list contains exactly the required devices
- Ensure no unnecessary devices are enabled

## Constraints / Guardrails
- Only enable devices explicitly tied to attributes
- Do not enable devices without clear policy justification
- Fixed setup devices (e.g., b) are enabled by default if untested

## Output
Enabled device IDs matching the booking's attributes and venue policy
