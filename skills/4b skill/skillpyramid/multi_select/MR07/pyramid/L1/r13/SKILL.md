---
name: multi-select-mr07-r13
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory confirms that the required devices for the booking are **a (Main lighting)**, **b (Door occupancy sign)**, **c (Projector)**, **d (Video conferencing terminal)**, and **e (Lectern amplification)**.  

**Supported Rules:**  
1. **Training session (true):** Requires the projector (**c**) and lectern amplification (**e**) for presentation support.  
2. **Remote attendees (true):** Mandates the video conferencing terminal (**d**) for remote participation.  
3. **Small group (false for large_meeting) and no breakout groups (false):** Suggests basic lighting (**a**) and a door sign (**b**) for general use.  

**Unresolved Alternatives:**  
- The whiteboard link (**f**) was not enabled, though it might be relevant for training. The evidence does not confirm its necessity here.  
- The decorative lights (**x**) and background music (**y**) are not required, as the final on-list excludes them.  

**Evidence Exclusions:**  
- The whiteboard link (**f**) is ruled out as unnecessary in this context.  
- Devices like **x** and **y** are not required based on the booking attributes.  

**Applicability:**  
The policy aligns with the trajectory’s successful outcome, where the on-list includes exactly the devices enabled in the steps. The final `ready()` call confirms the correct setup.

# Enable Devices Based on Attributes

## Purpose
This skill delegates device enabling to a policy-driven method, ensuring only required devices are active based on booking attributes.

## When to Use
- When attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined
- When a fixed setup policy applies for always-required devices

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
[reuse skill: enable-devices-based-on-attributes | when: attributes are defined | provides: device enabling based on policy]

## Verification
- Confirm on-list contains exactly the required devices
- Ensure no unnecessary devices are enabled

## Constraints / Guardrails
- Only enable devices explicitly tied to attributes
- Do not enable devices without clear policy justification
- Fixed setup devices (e.g., b) are enabled by default if untested

## Output
Enabled device IDs matching the booking's attributes and venue policy
