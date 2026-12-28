---
name: multi-select-mr01-r03
description: |
  **Skill Output**
---

The trajectory confirms that the required devices for this booking are determined by applying attribute-based rules and venue-fixed policies through the device-selection-logic skill.

# Multi-Select MR01-R03

## Purpose
Applies attribute-based device selection logic and venue policies to determine required devices for bookings.

## When to Use
- When selecting devices for bookings with multiple attributes (training, remote attendees, breakout groups, etc.)
- When venue policies dictate default device configurations
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
1. [reuse skill: device-selection-logic | when: attributes and policies are defined | provides: validated device list]
2. Confirm all required devices are enabled based on attribute rules
3. Ensure no unnecessary devices are included (e.g., background music for small groups)
4. Verify alignment with venue-fixed policies for always-on devices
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
