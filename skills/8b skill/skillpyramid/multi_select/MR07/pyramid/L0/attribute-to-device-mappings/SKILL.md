---
name: attribute-to-device-mappings
description: |
  Provides direct mappings between meeting attributes and required devices
---

# Attribute-to-Device Mappings

## Purpose
Defines the required devices based on meeting attributes to ensure proper room setup.

## When to Use
When configuring devices for a meeting based on attributes like `remote_attendees`, `breakout_groups`, `presentation`, `large_meeting`, and `training`.

## Inputs / Expected Context
- `remote_attendees`: Boolean indicating remote attendance
- `breakout_groups`: Boolean indicating group splitting
- `presentation`: Boolean indicating presentation needs
- `large_meeting`: Boolean indicating group size
- `training`: Boolean indicating training session

## Workflow
[reuse skill: attribute-to-device-mappings | when: device requirements are needed | provides: mappings based on attributes]
- **remote_attendees = true** → enable `d` (Video conferencing terminal)
- **breakout_groups = true** → enable `f` (Shared whiteboard link)
- **presentation = true** → enable `c` (Projector) and `e` (Lectern amplification)
- **large_meeting = true** → enable `a` (Main lighting) and `b` (Door occupancy sign)
- **training = true** → enable `e` (Lectern amplification) and `c` (Projector) for audio/visual support

## Verification
Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success.

## Constraints / Guardrails
- Devices are required based on attribute values, not names.
- No device is tied to more than two attributes.
- Training requires `e` and `c` for audio/visual support, even without explicit presentation.

## Output
Mapped device IDs (`a`, `b`, `c`, `d`, `e`, `f`) based on attribute values.
