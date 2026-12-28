---
name: multi-select-mr01-r19
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory enables devices `d` (Video conferencing terminal), `c` (Projector), `e` (Lectern amplification), `a` (Main lighting), `b` (Door occupancy sign), `f` (Shared whiteboard link), and `y` (Decorative lights), but the final on-list fails the task.  

**Supported Rules**  
1. **`d` (Video conferencing terminal)** is required due to `remote_attendees = true` (for remote participation) and `large_meeting = true` (for large group needs).  
2. **`c` (Projector)** is required because `presentation = true` (for visual aids).  
3. **`e` (Lectern amplification)** is required for `presentation = true` (to support audio).  
4. **`a` (Main lighting)** is likely required for `large_meeting = true` (general lighting for a large space).  
5. **`b` (Door occupancy sign)** is enabled but not explicitly required by attributes. Its inclusion is untested and may depend on venue policy.  

**Excluded Devices**  
- **`f` (Shared whiteboard link)** is enabled but not required. The request does not mention collaboration tools, and `training = false` (no training session) rules it out.  
- **`y` (Decorative lights)** is enabled but not required. The request specifies no mention of aesthetics or ambiance.  

**Unresolved Alternatives**  
- **`b` (Door occupancy sign)**: Enabled in the trajectory, but its necessity for `large_meeting` is unproven. The policy does not explicitly link `large_meeting` to this device.  
- **`x` (Background music)**: Not enabled, which aligns with no mention of ambient sound.  

**Conclusion**  
The trajectory includes unnecessary devices (`f`, `y`) and potentially unrequired ones (`b`). The correct on-list should include `d`, `c`, `e`, `a`, and possibly `b` (if required by venue policy). The failure indicates excess devices, not missing ones.

# Device Selection for Booking Scenario

## Purpose
A specific application of the device-selection logic to determine required devices for a booking scenario based on attributes and venue policies.

## When to Use
- When applying device-selection rules to a specific booking scenario
- When resolving conflicts between attribute requirements and venue policies
- When validating device selections against attribute-based rules

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
[reuse skill: device-selection-logic | when: booking attributes | provides: validated device list]
1. Evaluate booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
2. Apply attribute-specific device rules:
   - Projector (c) for presentation (true) or training (true)
   - Video conferencing terminal (d) for remote_attendees (true)
   - Shared whiteboard link (f) for breakout_groups (true)
   - Lectern amplification (e) for presentation (true)
   - Main lighting (a) for large_meeting (true)
   - Door occupancy sign (b) for large_meeting (true) or venue policy
3. Apply venue-fixed policies:
   - Always-on devices (e.g., main lighting, door sign)
   - Contextual requirements (e.g., background music for large groups)
4. Resolve conflicts between attribute rules and fixed policies
5. Validate final device list against attribute requirements and policy constraints

## Verification
- Confirm all required devices are enabled based on attribute rules
- Ensure no unnecessary devices are included (e.g., background music for small groups)
- Verify alignment with venue-fixed policies for always-on devices
- Check that attribute-specific rules are correctly applied

## Constraints / Guardrails
- Do not assume devices are required unless proven by attributes or policies
- Avoid including devices not explicitly required by attributes
- Respect venue-fixed policies for always-on devices
- Resolve conflicts by prioritizing attribute rules over fixed policies when applicable

## Output
A validated list of required devices that:
- Matches attribute-specific rules
- Aligns with venue-fixed policies
- Contains no unnecessary devices
- Reflects the correct balance between attribute requirements and policy defaults
