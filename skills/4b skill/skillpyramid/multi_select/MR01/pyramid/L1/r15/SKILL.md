---
name: multi-select-mr01-r15
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory indicates that devices `a` (Main lighting), `c` (Projector), and `e` (Lectern amplification) were enabled, but the task failed, suggesting at least one required device was missing.  

**Supported Rules:**  
1. **Training (true)** requires a projector (`c`) for presentations.  
2. **Presentation (true)** necessitates lectern amplification (`e`) for audio support.  
3. **Main lighting (a)** is always required for any event.  
4. **Remote attendees (false)** rules out video conferencing terminal (`d`) and background music (`x`).  
5. **Breakout groups (false)** eliminates the need for additional group-specific devices.  

**Unresolved Alternatives:**  
- **Shared whiteboard link (`f`)** is untested. The initial request does not mention a whiteboard, but training sessions might require it. The trajectory omitted `f`, leading to a failed task, but evidence does not confirm its necessity.  

**Excluded Possibilities:**  
- **Video conferencing terminal (`d`)** is excluded due to `remote_attendees` being false.  
- **Decorative lights (`y`)** and **background music (`x`)** are unnecessary given the in-person, small-group context.  

**Applicability:**  
Devices `a`, `c`, and `e` are definitively required. The failure implies `f` might be needed, but its inclusion is unconfirmed by the request or policy. Further evidence is required to resolve this ambiguity.

# multi-select-mr01-r15

## Purpose
A concrete application of device selection logic based on booking attributes and venue policies, with integration of reusable decision-making framework.

## When to Use
- When selecting devices for bookings with multiple attributes (training, remote attendees, breakout groups, etc.)
- When venue policies dictate default device configurations
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
1. [reuse skill: device-selection-logic | when: evaluating attributes | provides: attribute-based device requirements]
2. [reuse skill: device-selection-logic | when: applying policies | provides: venue-fixed device configurations]
3. [reuse skill: device-selection-logic | when: resolving conflicts | provides: priority resolution between rules and policies]
4. [reuse skill: device-selection-logic | when: validating list | provides: final device validation]

## Verification
- Confirm all required devices are enabled based on attribute rules
- Ensure no unnecessary devices are included (e.g., background music for small groups)
- Verify alignment with venue-fixed policies for always-on devices
- Check that attribute-specific rules are correctly applied through the reusable logic

## Constraints / Guardrails
- Do not assume devices are required unless proven by attributes or policies
- Avoid including devices not explicitly required by attributes
- Respect venue-fixed policies for always-on devices
- Resolve conflicts by prioritizing attribute rules over fixed policies when applicable
- Ensure the reusable logic is correctly applied at each decision point

## Output
A validated list of required devices that:
- Matches attribute-specific rules
- Aligns with venue-fixed policies
- Contains no unnecessary devices
- Reflects the correct balance between attribute requirements and policy defaults
