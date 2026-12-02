---
name: device-configuration-based-on-booking-attributes
description: |
  High-level capability to configure room devices based on booking attributes and policy rules
---

# Device Configuration Based on Booking Attributes

## Purpose
Establish a reusable framework for mapping booking attributes to device states using policy rules.

## When to Use
When configuring room equipment for meetings, training sessions, or events with specific attributes like training, large_meeting, breakout_groups, presentation, and remote_attendees.

## Inputs / Expected Context
- Booking attributes (training, large_meeting, breakout_groups, presentation, remote_attendees)
- Device catalog with required-on/off rules based on attribute combinations
- Initial device states from the room's current configuration

## Workflow
1. Evaluate booking attributes to identify required device states
2. [reuse skill: multi-select-mr04-r20 | when: attributes are evaluated | provides: device configuration based on attributes]
3. Adjust device states to match target configuration
4. Verify final state aligns with attribute requirements and policy constraints

## Verification
- Confirm all required devices are on and unrequired devices are off
- Validate device states match the target configuration derived from attributes
- Ensure no device is toggled beyond necessary for attribute requirements

## Constraints / Guardrails
- Devices must be configured based on up to two attributes per device
- Policy rules take precedence over initial device states
- Unconfirmed device requirements should not be toggled without evidence
- Attributes not explicitly tied to device requirements are considered irrelevant

## Output
A device configuration that satisfies all attribute-based requirements, ensuring optimal room setup for the booking type.
