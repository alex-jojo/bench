---
name: device-alloc-attr-based
description: |
  Device Allocation Based on Booking Attributes
---

# Device Allocation Based on Booking Attributes

## Purpose
A high-level pattern for determining required devices in training and meeting bookings by applying attribute-driven rules to a fixed setup policy.

## When to Use
When allocating devices for training sessions, meetings, or events with specific attributes like training status, presentation needs, remote attendance, breakout groups, and meeting size.

## Inputs / Expected Context
- Boolean attributes: training, presentation, remote_attendees, breakout_groups, large_meeting
- Venue's fixed setup policy (always-on devices)
- Device catalog with enabled/disabled status

## Workflow
1. Apply attribute-based rules to determine required devices:
   - Training → projector, whiteboard, amplification
   - Presentation → projector, amplification
   - Remote attendees → video conferencing
   - Breakout groups → shared whiteboard
   - Large meeting → main lighting
2. Activate devices based on policy and attribute requirements
3. Validate that enabled devices match the required set for the booking attributes

## Verification
- Confirm that the final on-list contains exactly the devices required by the attributes
- Ensure no extra devices are enabled that aren't mandated by the attributes
- Verify that the fixed setup policy's always-on devices are properly included

## Constraints / Guardrails
- Policy takes precedence over individual attribute rules
- Attributes override fixed policy when explicitly stated
- No device is required unless explicitly mandated by attributes or policy
- Breakout groups and large meetings may require additional infrastructure

## Output
A set of enabled devices that match the booking attributes and venue policy, ensuring optimal setup for the event type and size.
