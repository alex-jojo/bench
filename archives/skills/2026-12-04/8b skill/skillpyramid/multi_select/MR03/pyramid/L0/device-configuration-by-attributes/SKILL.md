---
name: device-configuration-by-attributes
description: |
  Configures room devices based on booking attributes like training, breakout groups, and large meetings.
---

## Purpose
Determines the on/off state of room devices using a set of rules tied to attributes such as `training`, `breakout_groups`, `large_meeting`, `remote_attendees`, and `presentation`.

## When to Use
- When setting up a room based on specific booking attributes.
- When the room requires device states to align with the organizer's described group size, training needs, or remote participation.

## Inputs / Expected Context
- `training` (boolean): Indicates if a training session is planned.
- `breakout_groups` (boolean): Indicates if attendees will split into smaller groups.
- `large_meeting` (boolean): Indicates if the group is described as large.
- `remote_attendees` (boolean): Indicates if anyone will join remotely.
- `presentation` (boolean): Indicates if a presentation is planned.

## Workflow
1. **Device 'a'**: Always on. Required for large meetings and presentations.
2. **Device 'b'**: Always on. Required for training, breakout groups, and large meetings.
3. **Device 'c'**: On if `presentation` is true or `training` is true.
4. **Device 'd'**: On if `breakout_groups` is true and `large_meeting` is false. Off if `large_meeting` is true.
5. **Device 'e'**: On if `breakout_groups` is true or `large_meeting` is true.
6. **Device 'f'**: On if `training` is true or `breakout_groups` is true.
7. **Device 'x'**: Off if `remote_attendees` is true or `large_meeting` is true.
8. **Device 'y'**: Off if `remote_attendees` is true or `large_meeting` is true. On if `large_meeting` is true (conflict resolved by prioritizing `large_meeting` over `remote_attendees`).

## Verification
- Confirm device states match the target configuration after applying all rules.
- Ensure no device is left in an incorrect state (e.g., 'y' is on for large meetings, off otherwise).

## Constraints / Guardrails
- Rules are applied based on the priority of attributes: `large_meeting` overrides `breakout_groups` for device 'd' and 'y'.
- Always-on devices like 'a' and 'b' are not modified unless explicitly required by attributes.
- Conflicts are resolved by prioritizing the most specific attribute (e.g., `large_meeting` over `remote_attendees` for 'y').

## Output
- A list of devices that must be on or off based on the booking attributes, ensuring compliance with the room setup policy.
