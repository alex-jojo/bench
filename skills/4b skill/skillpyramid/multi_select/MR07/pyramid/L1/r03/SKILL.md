---
name: multi-select-mr07-r03
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that **Main lighting (a)**, **Projector (c)**, and **Lectern amplification (e)** are required for a training session with a presentation. These devices align with the attributes: `training = true`, `presentation = true`, and `large_meeting = false`. The `ready()` call failed because the on-list lacked **Shared whiteboard link (f)**, which is untested but plausible for a training session.  

**Rules Supported:**  
- **Always required:** `a` (lighting for presentations), `c` (projector for visual content), `e` (amplification for speaker clarity).  
- **Ruled out:** `d` (video conferencing terminal) due to `remote_attendees = false`.  

**Unresolved Alternatives:**  
- **f (Shared whiteboard link)** may be required for training sessions, but the request did not explicitly mention it. The failure to enable `f` suggests it might be necessary, but this remains unconfirmed by the evidence.  
- **b (Door occupancy sign)** or **x (Background music)** are not required based on the provided attributes.  

**Conclusion:**  
The correct devices include `a`, `c`, `e`, and possibly `f`. The trajectory’s failure to enable `f` indicates an unresolved need, but no definitive evidence confirms it.

# Enable Devices for Training with Presentation

## Purpose
This skill delegates device enabling to a policy-driven system that applies venue rules to booking attributes.

## When to Use
- When a training session with presentation is scheduled
- When attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
[reuse skill: enable-devices-based-on-attributes | when: training and presentation are true | provides: device enabling per policy]
1. Delegate to the policy-driven device enabler for training sessions with presentations.
2. The system will automatically enable: a (main lighting), c (projector), e (lectern amplification), and potentially f (shared whiteboard link) based on attributes and fixed setup policy.
3. Verify the on-list contains exactly the required devices.

## Verification
- Confirm on-list contains exactly the required devices
- Ensure no unnecessary devices are enabled

## Constraints / Guardrails
- Only enable devices explicitly tied to attributes
- Do not enable devices without clear policy justification
- Fixed setup devices (e.g., b) are enabled by default if untested

## Output
Enabled device IDs matching the booking's attributes and venue policy
