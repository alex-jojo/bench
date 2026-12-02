---
name: device-config-policy-attr-driven
description: |
  **Device Configuration Policy Based on Booking Attributes**
---

# Device Configuration Policy Based on Booking Attributes

## Purpose
A high-level policy that maps booking attributes to device states, ensuring rooms are configured based on up to two relevant attributes (e.g., training, breakout_groups, remote_attendees).

## When to Use
- When booking attributes (training, presentation, large_meeting, breakout_groups, remote_attendees) influence device requirements.
- For scenarios requiring device states determined by attribute combinations (e.g., training + breakout_groups).

## Inputs / Expected Context
- Booking attributes: training, presentation, large_meeting, breakout_groups, remote_attendees.
- Initial device states from the catalog.
- Policy constraints: devices are required by at most two attributes.

## Workflow
1. **Attribute Evaluation**: Identify up to two booking attributes that influence device states (e.g., training + breakout_groups).
2. **Device Mapping**: Apply attribute-specific rules to determine which devices must be on/off (e.g., breakout_groups → devices a, b on; remote_attendees → device x on).
3. **State Adjustment**: Toggle devices to match the target state derived from the policy, ensuring no device is required by more than two attributes.
4. **Validation**: Confirm the final state matches the policy's requirements via the `ready()` call.

## Verification
- Final device on-list matches the target state derived from the booking attributes.
- Task_success is true if all required devices are on and others are off, per the policy.

## Constraints / Guardrails
- Devices are only required by up to two attributes.
- Initial device states may be overridden if they conflict with the policy.
- Policy does not allow devices to be on/off based on attributes not explicitly tested in the trajectory.

## Output
A device configuration state that aligns with the booking attributes, ensuring devices are on/off based on up to two relevant attributes and the fixed policy.
