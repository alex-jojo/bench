---
name: device-configuration-and-setup-based-on-booking-attributes
description: |
  **Device Configuration and Setup Based on Booking Attributes**
---

## Purpose
A high-level skill that abstracts the common pattern of determining device states based on booking attributes, ensuring devices are configured and set up according to the venue's policy and booking requirements.

## When to Use
When a room needs to be set up for a booking with specific attributes (e.g., training, presentation, breakout groups) and device states must be determined based on the intersection of attributes and the venue's fixed policy.

## Inputs / Expected Context
- Booking attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`
- Device catalog: A list of devices and their required states based on attribute combinations
- Initial device state: The starting state of all devices

## Workflow
1. **Attribute Analysis**: Identify all booking attributes (e.g., `training: true`, `breakout_groups: true`) and their logical relationships.
2. **Policy Application**: Apply the venue's policy, which allows devices to be on based on up to two attributes. For each device, determine if it should be on or off based on the attributes.
3. **Device State Adjustment**: Toggle devices to match the target state derived from the attributes and policy. Devices not influenced by attributes remain in their initial state.
4. **Validation**: Confirm that all required devices are on and others are off. Use the `ready()` function to finalize the setup if the target state is achieved.

## Verification
- All devices required by the booking attributes are on.
- All devices not required by the attributes are off.
- The final state matches the target state defined by the policy and attributes.

## Constraints / Guardrails
- Devices can only be influenced by up to two attributes at a time.
- The policy must be strictly followed; no device can be forced on/off beyond the defined attributes.
- The device catalog must be fully specified to ensure accurate state determination.

## Output
A finalized room state where devices are configured and set up according to the booking attributes and the venue's policy, with all required devices on and others off.
