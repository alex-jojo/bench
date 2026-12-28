---
name: multi-select-mr01-r11
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory confirms that for the given conditions (small group, remote attendees, training session, no presentation, no breakout groups), the required devices are **d (Video conferencing terminal)**, **a (Main lighting)**, **e (Lectern amplification)**, and **b (Door occupancy sign)**.  

**Supported Rules**:  
- **Remote attendees (true)** necessitate **d** (video conferencing terminal).  
- **Training session (true)** implies **a** (lighting) and **e** (amplification) for general setup.  
- **Small group (true)** and **no breakout groups (false)** mean **b** (door sign) is included per the venue’s fixed policy.  

**Excluded Possibilities**:  
- **f (Shared whiteboard link)** is not required, as no mention of whiteboarding or breakout groups is in the request.  
- **x (Background music)** and **y (Decorative lights)** are untested and ruled out due to lack of explicit need in the request.  

**Unresolved Alternatives**:  
- **f** might be required in some scenarios, but the evidence here excludes it.  
- **x/y** could be relevant for ambiance, but the task’s success with the four devices confirms they are unnecessary for this case.  

**Key Evidence**:  
- The final `ready()` call succeeded with exactly four devices, matching the trajectory’s on-list.  
- The policy requires aligning with the venue’s fixed setup, which includes **d, a, e, b** for this context.

# Device Selection Logic (Reused)

## Purpose
A reusable framework for evaluating device requirements by applying attribute-based rules and venue-fixed policies to select devices.

## When to Use
- When selecting devices for bookings with multiple attributes (training, remote attendees, breakout groups, etc.)
- When venue policies dictate default device configurations
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
[reuse skill: device-selection-logic | when: evaluating device requirements | provides: attribute-based device selection with policy alignment]

1. Evaluate attribute values (true/false) for training, remote attendees, breakout groups, large meeting, and presentation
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
