---
name: multi-select-mr07-r12
description: |
  Skill: Device Requirements for Large Training Sessions with Remote Attendees and Presentations using shared mappings
---

# Device Requirements for Large Training Sessions with Remote Attendees and Presentations  

## Purpose
Determines device requirements for large training sessions with remote attendees and presentations by reusing shared attribute-to-device mappings.

## When to Use
When configuring devices for a training session with `large_meeting`, `remote_attendees`, and `presentation` attributes.

## Inputs / Expected Context
- `remote_attendees`: Boolean indicating remote attendance
- `breakout_groups`: Boolean indicating group splitting
- `presentation`: Boolean indicating presentation needs
- `large_meeting`: Boolean indicating group size
- `training`: Boolean indicating training session

## Workflow
[reuse skill: attribute-to-device-mappings | when: remote_attendees, breakout_groups, presentation, large_meeting, training | provides: device mappings]

## Verification
Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success.

## Constraints / Guardrails
- Devices are required based on attribute values, not names.
- No device is tied to more than two attributes.
- Training requires `e` and `c` for audio/visual support, even without explicit presentation.

## Output
Mapped device IDs (`a`, `b`, `c`, `d`, `e`, `f`) based on attribute values.
