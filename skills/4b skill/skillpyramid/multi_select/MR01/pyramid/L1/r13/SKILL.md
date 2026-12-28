---
name: multi-select-mr01-r13
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory indicates that devices `c` (Projector), `e` (Lectern amplification), and `b` (Door occupancy sign) are supported by the evidence as required. The evidence rules out `d` (Video conferencing terminal) because `remote_attendees` is false, and `x` (Background music) is untested. The inclusion of `a` (Main lighting) and `d` (Video conferencing terminal) in the on-list caused the task to fail, as they are not justified by the attributes.  

**Rules Supported:**  
- **Presentation (true):** Requires `c` (Projector) and `e` (Lectern amplification).  
- **Breakout groups (true):** Suggests `c` (Projector) for group use, though not explicitly confirmed.  
- **Large meeting (true):** Suggests `b` (Door occupancy sign) for crowd management.  

**Unresolved Alternatives:**  
- **Background music (`x`):** Not required by any attribute; its inclusion is untested.  
- **Main lighting (`a`):** Not explicitly tied to any attribute; its presence is unverified.  

**Evidence Exclusions:**  
- `d` (Video conferencing terminal) is excluded due to `remote_attendees` being false.  
- `x` (Background music) is untested and not required by the facts.  

**Final Note:**  
The on-list must include only `c`, `e`, and `b` to align with the recorded conditions. Extra devices like `a`, `d`, and `x` are unverified and cause failure.

# Device Selection for Booking Attributes

## Purpose
A concrete implementation of device selection logic based on booking attributes and venue policies, leveraging a reusable framework for attribute-based device determination.

## When to Use
- When selecting devices for bookings with multiple attributes (training, remote attendees, breakout groups, etc.)
- When venue policies dictate default device configurations
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
1. Evaluate attribute values (true/false) for training, remote attendees, breakout groups, large meeting, and presentation
2. [reuse skill: device-selection-logic | when: attributes are evaluated | provides: device selection based on attribute rules and venue policies]
3. Apply attribute-specific device rules:
   - Projector (c) for presentation (true) or training (true)
   - Video conferencing terminal (d) for remote_attendees (true)
   - Shared whiteboard link (f) for breakout_groups (true)
   - Lectern amplification (e) for presentation (true)
   - Main lighting (a) for large_meeting (true)
   - Door occupancy sign (b) for large_meeting (true) or venue policy
4. Apply venue-fixed policies:
   - Always-on devices (e.g., main lighting, door sign)
   - Contextual requirements (e.g., background music for large groups)
5. Resolve conflicts between attribute rules and fixed policies
6. Validate final device list against attribute requirements and policy constraints

## Verification
- Confirm all required devices are enabled based on attribute rules
- Ensure no unnecessary devices are included (e.g., background music for small groups)
- Verify alignment with venue-fixed policies for always-on devices
- Check that attribute-specific rules are correctly applied
- [reuse skill: device-selection-logic | when: final list is validated | provides: confirmation of device selection compliance]

## Constraints / Guardrails
- Do not assume devices are required unless proven by attributes or policies
- Avoid including devices not explicitly required by attributes
- Respect venue-fixed policies for always-on devices
- Resolve conflicts by prioritizing attribute rules over fixed policies when applicable
- Ensure the reuse of device-selection-logic does not override venue-specific defaults

## Output
A validated list of required devices that:
- Matches attribute-specific rules
- Aligns with venue-fixed policies
- Contains no unnecessary devices
- Reflects the correct balance between attribute requirements and policy defaults
