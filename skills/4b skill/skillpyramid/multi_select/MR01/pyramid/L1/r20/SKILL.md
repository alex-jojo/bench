---
name: multi-select-mr01-r20
description: |
  **Skill Output:**
---

**Skill Output:**  
The observations establish that **projector (c)** and **video conferencing terminal (d)** are required for the booking due to the **presentation** (true) and **remote_attendees** (true) attributes. The **main lighting (a)** and **door occupancy sign (b)** are enabled but not ruled out by the attributes, leaving their necessity unresolved.  

**Rules Supported by Evidence:**  
- **Projector (c):** Required for a presentation (true).  
- **Video conferencing terminal (d):** Required for remote attendees (true).  

**Unresolved Alternatives:**  
- **Main lighting (a):** Not directly tied to any attribute but enabled in the trajectory.  
- **Door occupancy sign (b):** Not explicitly required by attributes but included in the final on-list.  

**Policy Notes:**  
- The trajectory confirms that **c** and **d** are required, but **a** and **b** may be included for other unspecified reasons (e.g., default policies or contextual factors not aligned with the five attributes).  
- A single example (this trajectory) cannot confirm a universal rule, so **a** and **b** remain untested possibilities.  

**Trajectory ID:** R20  
**Key Observations:**  
- Enabled devices: `a`, `c`, `b`, `d` (final on-list).  
- Successful outcome indicates all enabled devices are required, but attributes only explicitly justify `c` and `d`.

# Device Selection for Booking

## Purpose
A concrete implementation of device selection logic that applies attribute-based rules and venue-fixed policies to determine required devices for a booking.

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
2. [reuse skill: device-selection-logic | when: attributes and policies are known | provides: device requirements based on attribute rules and venue policies]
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
