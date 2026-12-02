---
name: room-setup-policy-based-on-booking-attributes
description: |
  **Room Setup Policy Based on Booking Attributes**
---

## Purpose
A high-level policy that maps booking attributes to device states, ensuring rooms are configured according to the organizer's needs.

## When to Use
When setting up a room based on booking attributes (training, breakout_groups, large_meeting, remote_attendees, presentation).

## Inputs / Expected Context
- Booking attributes: training, breakout_groups, large_meeting, remote_attendees, presentation.
- Initial device states.

## Workflow
1. **Attribute Analysis**: Evaluate the booking attributes to determine which devices require activation or deactivation.
2. **Device Rules**: Apply the policy that each device is on/off based on at most two attributes. For example:
   - Training → device a on.
   - Breakout_groups → devices d, e on.
   - Large_meeting → devices a, b, d on.
3. **State Adjustment**: Turn devices on/off according to the policy, ensuring all required devices are on and others are off.
4. **Final Verification**: Confirm the final state matches the target using `ready()`.

## Verification
- Check if all required devices are on and others are off.
- Confirm the final on-list matches the target state derived from the booking attributes.

## Constraints / Guardrails
- Each device is required by at most two attributes.
- Devices not tied to attributes remain in their initial state.
- Policy allows for exceptions (e.g., fixed devices not linked to attributes).

## Output
A device state configuration that aligns with the booking attributes, ensuring the room is ready for the event.
