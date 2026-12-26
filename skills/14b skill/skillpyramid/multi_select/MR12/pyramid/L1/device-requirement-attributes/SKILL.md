---
name: device-requirement-attributes
description: |
  Determine required devices based on attribute combinations
---

# Attribute-Based Device Setup

## Purpose
Identify which devices are required for a booking based on specific attribute combinations (e.g., remote_attendees, presentation, large_meeting, breakout_groups).

## When to Use
When configuring devices for a booking with known attributes like remote_attendees, presentation, large_meeting, breakout_groups, or training status.

## Inputs / Expected Context
- Attributes from the booking request: remote_attendees, presentation, large_meeting, breakout_groups, training
- Device catalog mapping (ID to name)

## Workflow
1. Check if main lighting (a) is always required for all bookings.
2. Enable door occupancy sign (b) if large_meeting is true.
3. Enable video conferencing terminal (d) if remote_attendees is true.
4. Enable projector (c) if presentation is true.
5. Enable shared whiteboard link (f) if breakout_groups is true.
6. Enable lectern amplification (e) if training is true.
7. Confirm no extra devices are enabled beyond those required by the attributes.

## Verification
- All required devices are enabled based on the attributes.
- No extra devices are enabled that are not justified by the attributes.
- The final on-list matches the expected set of required devices.

## Constraints / Guardrails
- Devices are only enabled if their corresponding attribute is explicitly true.
- Main lighting (a) is always required regardless of other attributes.
- Combinations of attributes may require multiple devices (e.g., large_meeting + remote_attendees requires b and d).

## Output
A complete list of device IDs (e.g., ["a", "b", "c", "d", "f"]) that are required based on the booking's attributes.
