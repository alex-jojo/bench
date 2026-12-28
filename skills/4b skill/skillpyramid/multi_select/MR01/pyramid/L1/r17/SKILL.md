---
name: multi-select-mr01-r17
description: |
  Skill Output
---

### Skill Output

**Supported Rules**:  
- **Large meeting (true)** requires **video conferencing terminal (d)** for remote attendees.  
- **Remote attendees (true)** necessitate **video conferencing terminal (d)**.  
- **Breakout groups (true)** demand **shared whiteboard link (f)** for collaborative work.  
- **Large meeting (true)** implies **main lighting (a)** for visibility.  
- **Remote attendees (true)** justify **background music (x)** for ambiance.  
- **Door occupancy sign (b)** is universally required for room status indication.  

**Excluded Possibility**:  
- **Lectern amplification (e)** is **ruled out** due to the absence of a planned presentation (fact: `presentation` is false). This device is not required by any attribute and was incorrectly enabled in the trajectory.  

**Unresolved Alternative**:  
- **Decorative lights (y)** are not explicitly required by any attribute and were not enabled. While they might be optional for ambiance, the evidence does not confirm their necessity.  

**Applicability**:  
- The on-list `["a", "b", "d", "e", "f", "x"]` includes **e (lectern amplification)**, which is **untested** and **excluded** by the absence of a presentation. The correct required devices are `["a", "b", "d", "f", "x"]`, but the trajectory’s failure indicates an extra device (e) that should not be included.  

**Trajectory ID**: R17  
**Observation**: The final on-list included an unnecessary device (e), leading to task failure.

# Device Selection Logic Application

## Purpose
A framework for applying attribute-based rules and venue-fixed policies to select devices, leveraging the device-selection-logic skill for operational execution.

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
2. [reuse skill: device-selection-logic | when: attributes and policies are evaluated | provides: applying attribute-based rules and venue policies to select devices]  
3. Validate final device list against attribute requirements and policy constraints  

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
