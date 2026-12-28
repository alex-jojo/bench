---
name: multi-select-mr01-r08
description: |
  **Skill Output**
---

The trajectory establishes that devices **a (Main lighting)**, **b (Door occupancy sign)**, **c (Projector)**, and **e (Lectern amplification)** are required for the booking. These devices align with the attributes:  
- **Training (true)**: Requires a projector (c) for presentation and lectern amplification (e) for audio support.  
- **Presentation (true)**: Confirmed via projector (c) and lectern (e).  
- **Breakout groups (true)**: No explicit device is required, but the setup remains valid without additional tools.  

**Tested Rule**:  
- **Projector (c)** is always required for training and presentation.  
- **Lectern amplification (e)** is required for presentation.  

**Unresolved Alternative**:  
- **Shared whiteboard link (f)** is not enabled in the trajectory, but its necessity could depend on breakout group activities. The evidence does not confirm or rule this out definitively.  

**Evidence-Based Exclusion**:  
- **Background music (x)** and **Decorative lights (y)** are unnecessary here, as the booking specifies a small, in-person group with no mention of ambiance.  

**Policy Note**:  
The fixed setup policy prioritizes core training and presentation tools (c, e) over optional amenities (b, a), with the door sign (b) as a contextual requirement. The trajectory’s success confirms the on-list includes exactly the required devices.

# Device Selection Output

## Purpose
Determine required devices for a booking by applying attribute-based rules and venue-fixed policies, leveraging a reusable logic skill for consistent device selection.

## When to Use
- When selecting devices for bookings with multiple attributes (training, remote attendees, breakout groups, etc.)
- When venue policies dictate default device configurations
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
1. Evaluate booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
2. [reuse skill: device-selection-logic | when: attributes evaluated | provides: device selection based on attributes and policies]
3. Resolve conflicts between attribute rules and fixed policies
4. Validate final device list against attribute requirements and policy constraints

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
