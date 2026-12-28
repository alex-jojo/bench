---
name: device-selection-pattern
description: |
  High-level pattern for determining required devices based on booking attributes and venue-fixed policies, delegating concrete operational logic to a lower-level skill.
---

# Device Selection Pattern

## Purpose
A reusable framework for evaluating device requirements by applying attribute-based rules and venue-fixed policies, delegating concrete operational logic to a lower-level skill.

## When to Use
- When selecting devices for bookings with multiple attributes (training, remote attendees, breakout groups, etc.)
- When venue policies dictate default device configurations
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
[reuse skill: device-selection-logic | when: applying attribute-based rules and venue-fixed policies | provides: concrete operational logic for device selection]
1. Confirm all required devices are enabled based on attribute rules
2. Ensure no unnecessary devices are included (e.g., background music for small groups)
3. Verify alignment with venue-fixed policies for always-on devices
4. Check that attribute-specific rules are correctly applied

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
- Ensure the delegate skill (device-selection-logic) correctly implements the operational logic

## Output
A validated list of required devices that:
- Matches attribute-specific rules
- Aligns with venue-fixed policies
- Contains no unnecessary devices
- Reflects the correct balance between attribute requirements and policy defaults
