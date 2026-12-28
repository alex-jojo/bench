---
name: multi-select-mr01-r09
description: |
  **Provisional Skill: Required Devices for Training Session**
---

# Provisional Skill: Required Devices for Training Session

## Purpose
Select devices for training sessions based on booking attributes and venue policies using a reusable logic framework.

## When to Use
- When determining required devices for training bookings
- When applying attribute-based rules (training, presentation, remote attendees)
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
[reuse skill: device-selection-logic | when: training is true | provides: validated device list]
1. Pass booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation) to device-selection-logic
2. Let logic apply attribute-specific rules and venue policies to determine required devices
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
