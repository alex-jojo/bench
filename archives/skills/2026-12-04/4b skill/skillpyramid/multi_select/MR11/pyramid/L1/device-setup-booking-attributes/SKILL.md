---
name: device-setup-booking-attributes
description: |
  High-level guidance for configuring room devices based on booking attributes like breakout_groups, training, and large_meeting.
---

# Device Setup Based on Booking Attributes

## Purpose
Provide a hierarchical policy for determining device states based on booking attributes, ensuring devices are on/off according to attribute combinations.

## When to Use
When booking attributes (breakout_groups, training, large_meeting, presentation, remote_attendees) dictate device requirements, and devices are required by up to two attributes.

## Inputs / Expected Context
- Booking attributes (breakout_groups, training, large_meeting, presentation, remote_attendees)
- Initial device states (on/off)
- Policy rules mapping attributes to device requirements

## Workflow
1. Evaluate all relevant attributes (up to two) for device requirements.
2. Apply attribute-specific device rules (e.g., breakout_groups → devices a, b, f on; training → devices c, e on).
3. Toggle devices to match target states based on attribute combinations.
4. Call `ready()` when all required devices are on and others are off.

## Verification
Confirm final device states match the target configuration derived from booking attributes and policy rules.

## Constraints / Guardrails
- Devices may be required by up to two attributes.
- Policy overrides initial device states when attributes require changes.
- Unresolved attribute combinations must be tested in separate scenarios.

## Output
A device configuration that aligns with booking attributes, ensuring the room is ready for the event as per the policy.
