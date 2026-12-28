---
name: multi-select-mr01-r06
description: |
  **Skill Output**
---

The trajectory indicates that devices **a (Main lighting)**, **b (Door occupancy sign)**, **e (Lectern amplification)**, and **f (Shared whiteboard link)** were enabled, but **d (Video conferencing terminal)** was incorrectly included, leading to a failed task.  

# Multi-Select MR01-R06

## Purpose
A concrete application of device selection logic based on booking attributes and venue policies.

## When to Use
- When determining required devices for a booking based on attributes (training, remote_attendees, breakout_groups, etc.)
- When resolving conflicts between attribute requirements and fixed policies
- When validating device lists against attribute rules and policy constraints

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
1. [reuse skill: device-selection-logic | when: evaluating booking attributes | provides: applying attribute-based rules and venue-fixed policies]
2. Validate final device list against attribute requirements and policy constraints
3. Confirm all required devices are enabled based on attribute rules
4. Ensure no unnecessary devices are included (e.g., background music for small groups)
5. Verify alignment with venue-fixed policies for always-on devices
6. Check that attribute-specific rules are correctly applied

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
