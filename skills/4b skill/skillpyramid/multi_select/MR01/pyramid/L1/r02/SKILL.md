---
name: multi-select-mr01-r02
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that for a **large meeting** with a **presentation** (and no training or breakout groups), the required devices are **Main lighting (a)**, **Door occupancy sign (b)**, **Projector (c)**, and **Lectern amplification (e)**.  

**Rules supported by evidence:**  
- **Large meeting (large_meeting = true):** Main lighting (a) is required.  
- **Presentation (presentation = true):** Projector (c) and Lectern amplification (e) are required.  
- **Door occupancy sign (b):** Enabled in this case, though the evidence does not explicitly tie it to attributes (e.g., large_meeting). This may reflect a **fixed setup policy** for large events, but this remains untested.  

**Unresolved alternatives:**  
- The **door occupancy sign (b)** could be required due to a fixed policy for large meetings, not explicitly tied to attributes. This is not ruled out by the evidence.  
- **Background music (x)** and **Decorative lights (y)** are not enabled, consistent with no training, no breakout groups, and no remote attendees.  

**Conclusion:**  
The on-list includes exactly the required devices for the given conditions. The fixed setup policy may explain the inclusion of the door sign (b), but this remains unverified by the evidence.

# Multi-Select MR01-R02

## Purpose
A concrete implementation of device selection logic for specific booking scenarios, leveraging a reusable framework for attribute-based device determination.

## When to Use
- When resolving device requirements for bookings with defined attributes (training, remote attendees, breakout groups, etc.)
- When applying venue-fixed policies to large meetings
- When validating device configurations against attribute rules and policy constraints

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
1. [reuse skill: device-selection-logic | when: evaluating device requirements | provides: validated device list based on attributes and policies]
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
