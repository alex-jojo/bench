---
name: multi-select-mr01-r01
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that for a training session with remote attendees, a presentation, and breakout groups, the required devices are **a (Main lighting)**, **b (Door occupancy sign)**, **c (Projector)**, **d (Video conferencing terminal)**, **e (Lectern amplification)**, and **f (Shared whiteboard link)**.  

**Rules supported by evidence:**  
1. **Projector (c)** is required for a presentation (true) and training (true).  
2. **Video conferencing terminal (d)** is required for remote attendees (true) and breakout groups (true).  
3. **Shared whiteboard link (f)** is required for training (true) and breakout groups (true).  
4. **Lectern amplification (e)** is required for a presentation (true).  
5. **Main lighting (a)** and **door occupancy sign (b)** are included in the successful on-list, but their necessity is not explicitly tied to attributes (e.g., small group size or breakout groups).  

**Unresolved alternatives:**  
- The **door occupancy sign (b)** may be part of a fixed policy, not directly tied to the attributes. While the trajectory includes it, evidence does not rule out scenarios where it is unnecessary.  
- **Main lighting (a)** is enabled but not explicitly required by any attribute, leaving open the possibility of alternative explanations (e.g., venue standard practice).  

**Conclusion:**  
The successful on-list confirms that devices **c, d, f, e** are required by the attributes, while **a and b** are included per the fixed policy. The trajectory does not definitively resolve whether **a and b** are always required or context-dependent.

# Multi-Select MR01-R01

## Purpose
A skill that delegates to a reusable device selection logic to determine required devices based on booking attributes and venue-fixed policies.

## When to Use
- When selecting devices for bookings with multiple attributes (training, remote attendees, breakout groups, etc.)
- When venue policies dictate default device configurations
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
1. [reuse skill: device-selection-logic | when: booking attributes and policies are evaluated | provides: validated device list]
2. Verify that the output from device-selection-logic matches attribute-specific rules
3. Ensure no unnecessary devices are included (e.g., background music for small groups)
4. Confirm alignment with venue-fixed policies for always-on devices
5. Check that attribute-specific rules are correctly applied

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
