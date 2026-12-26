---
name: device-configuration-based-on-booking-attributes
description: |
  **Device Configuration Based on Booking Attributes**
---

## Purpose
A high-level pattern for mapping meeting room booking attributes to device states, ensuring devices are configured according to policy and task requirements.

## When to Use
- When setting up a room based on booking attributes (training, breakout_groups, large_meeting, remote_attendees, presentation).
- When validating device configurations against task_success criteria.

## Inputs / Expected Context
- Booking attributes (training, breakout_groups, large_meeting, remote_attendees, presentation).
- Policy rules for device on/off states based on attribute combinations.
- Initial device states from the room's starting configuration.

## Workflow
1. **Attribute Mapping**: Identify devices required by the booking attributes. Devices are required by at most two attributes (e.g., training + large_meeting).
2. **Policy Application**: Set devices to "on" for required attributes and "off" for non-required ones, following the policy.
3. **Validation**: Confirm the final device state matches the target configuration using `ready()` and verify task_success criteria.

## Verification
- Use `ready()` to confirm all required devices are on and others are off.
- Task_success is determined by the final on-list matching the policy-targeted state.

## Constraints / Guardrails
- Devices are required by at most two attributes.
- Policy must explicitly define device states for valid attribute combinations.
- `ready()` must be called exactly once to finalize the configuration.

## Output
A device configuration state that aligns with the booking attributes, policy rules, and task_success criteria.
