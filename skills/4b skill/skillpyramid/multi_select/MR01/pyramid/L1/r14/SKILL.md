---
name: multi-select-mr01-r14
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory indicates that devices `d` (Video conferencing terminal), `c` (Projector), and `f` (Shared whiteboard link) are required for the booking. These align with the attributes:  
- **remote_attendees (true)** → `d` is needed for remote participation.  
- **training (true)** → `c` (projector) and `f` (whiteboard) are essential for training sessions.  
- **breakout_groups (true)** → No additional devices are required beyond the base setup.  

**Unsupported Possibility:**  
The inclusion of `a` (Main lighting), `b` (Door occupancy sign), `e` (Lectern amplification), and `y` (Decorative lights) is untested. While `a` and `b` might be considered "always on" in some contexts, the trajectory’s failure suggests these are unnecessary for the given conditions.  

**Evidence-Ruled-Out:**  
- **Presentation (false)** → `e` (amplification) is not required.  
- **Large meeting (false)** → No need for extra devices beyond the base setup.  

**Unresolved Alternatives:**  
- **`y` (Decorative lights):** Not required for training with remote attendees.  
- **`a` (Main lighting):** May be always on, but the trajectory’s failure implies it is not strictly required here.  

**Final Rule:**  
Devices `d`, `c`, and `f` are required. All other devices are unnecessary for this booking.

# Device Selection for Booking

## Purpose
A specific application of device selection logic using attribute-based rules and venue-fixed policies to determine required devices for a booking.

## When to Use
- When selecting devices for a booking with defined attributes (training, remote attendees, breakout groups, etc.)
- When venue policies dictate default device configurations
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
1. Evaluate booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
2. [reuse skill: device-selection-logic | when: attributes and policies are evaluated | provides: device requirements based on attribute rules and policies]
3. Validate final device list against attribute requirements and policy constraints
4. Confirm required devices match the booking's needs and venue policies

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
