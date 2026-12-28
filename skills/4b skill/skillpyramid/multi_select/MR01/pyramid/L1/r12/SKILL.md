---
name: multi-select-mr01-r12
description: |
  Skill Output
---

### Skill Output

**Supported Rules**  
- **Breakout groups (true)** require the **Shared whiteboard link (f)**. The trajectory failed because this device was not enabled.  
- **Large meeting (true)** requires **Main lighting (a)** and **Projector (c)**, both of which were enabled.  
- **Breakout groups (true)** may also require **Lectern amplification (e)** for audio support in smaller groups, which was enabled.  
- **Background music (y)** was enabled, but its necessity is untested (no attribute directly links to it).  

**Evidence for Inclusion**  
- **Device f (Shared whiteboard link)** was not enabled in the trajectory, leading to a failed task. The policy requires it for breakout groups (true).  

**Evidence for Exclusion**  
- **Device d (Video conferencing terminal)** is unnecessary since **remote_attendees is false**.  

**Unresolved Alternatives**  
- **Device y (Background music)** may be required for large meetings, but this is untested. The trajectory enabled it, but its necessity is not confirmed by attributes.  

**Applicability**  
- **Breakout groups (true)** → **f (Shared whiteboard link)** is required.  
- **Large meeting (true)** → **a (Main lighting)** and **c (Projector)** are required.  
- **Breakout groups (true)** → **e (Lectern amplification)** is optionally required.  

**Final Note**  
The trajectory failed due to missing **f (Shared whiteboard link)**, which is required for breakout groups. Other devices (a, c, e, y) were enabled based on plausible policies, but **y** remains untested.

# Device Selection for Booking Attributes

## Purpose
A concrete implementation of device selection logic based on booking attributes and venue policies, leveraging a reusable framework for attribute-based decision-making.

## When to Use
- When selecting devices for bookings with multiple attributes (training, remote attendees, breakout groups, etc.)
- When venue policies dictate default device configurations
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
1. [reuse skill: device-selection-logic | when: applying attribute-based rules | provides: device selection logic]
2. Evaluate attribute values (true/false) for training, remote attendees, breakout groups, large meeting, and presentation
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
