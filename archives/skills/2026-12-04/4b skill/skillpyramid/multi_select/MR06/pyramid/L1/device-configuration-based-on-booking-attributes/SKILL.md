---
name: device-configuration-based-on-booking-attributes
description: |
  **Abstract Skill: Configures room devices based on booking attributes**
---

## Purpose
Defines a high-level pattern for determining device states according to booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups), ensuring devices are on/off based on policy rules.

## When to Use
When booking attributes dictate device requirements, and devices must be configured to align with attribute combinations (up to two attributes per device).

## Inputs / Expected Context
- Booking attributes: presentation, remote_attendees, training, large_meeting, breakout_groups.
- Initial device states (on-list).
- Policy: Devices are required based on up to two attributes.

## Workflow
1. Evaluate booking attributes to identify relevant combinations (e.g., training + breakout_groups).
2. Apply policy rules to determine which devices must be on/off for each attribute pair.
3. Adjust device states to match the target configuration (on devices per rules, off others).
4. Confirm readiness by ensuring all required devices are on and others are off.

## Verification
- All required devices are on in the final on-list.
- All non-required devices are off in the final on-list.
- Task_success is confirmed via final state alignment with policy.

## Constraints / Guardrails
- Only two attributes may influence a device’s state at a time.
- Devices are not required by untested or conflicting attributes.
- Initial states may differ from target, but final states must match policy.

## Output
A device configuration where devices are on/off based on booking attributes, adhering to the policy of up to two attributes per device.
