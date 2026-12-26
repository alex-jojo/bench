---
name: device-configuration-booking-attributes
description: |
  **Device Configuration Based on Booking Attributes**
---

## Purpose
A high-level skill that maps booking attributes to device states for room setup, ensuring devices are on/off according to the venue's fixed policy.

## When to Use
When configuring a room based on booking attributes (e.g., breakout_groups, large_meeting, training, presentation, remote_attendees).

## Inputs / Expected Context
- Booking attributes: breakout_groups, large_meeting, training, presentation, remote_attendees.
- Device catalog: list of devices and their required states based on attributes.

## Workflow
1. **Attribute Analysis**: Identify which attributes are true (e.g., breakout_groups: true, training: true).
2. **Policy Mapping**: Apply the venue's fixed policy to determine which devices must be on/off based on attribute combinations.
3. **Device Adjustment**: Sequentially turn devices on/off as needed, ensuring each device is set to its target state.
4. **Final Verification**: Confirm all required devices are on and others are off, then call `ready()`.

## Verification
- All devices required by true attributes are on.
- All devices not required by any attributes are off.
- The final on-list matches the target state defined by the policy.

## Constraints / Guardrails
- Each device is controlled by at most two attributes.
- The policy must be followed strictly; no device can be left in an incorrect state.
- Only one `ready()` call is allowed at the end.

## Output
A final room state where devices are on/off according to the booking attributes and the venue's setup policy.
