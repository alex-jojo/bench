---
name: multi-select-mr07-r06
description: |
  Skill: Device Enablement for Large Meetings with Presentation and Breakout Groups using shared mappings
---

# Device Enablement for Large Meetings with Presentation and Breakout Groups using shared mappings

## Purpose
Configures devices for large meetings with presentation and breakout groups by reusing attribute-to-device mappings.

## When to Use
When setting up a room for a large meeting (`large_meeting = true`) with a presentation (`presentation = true`) and breakout groups (`breakout_groups = true`), where training is not required (`training = false`) and all attendees are in-person (`remote_attendees = false`).

## Inputs / Expected Context
- `large_meeting`: Boolean indicating group size
- `presentation`: Boolean indicating presentation needs
- `breakout_groups`: Boolean indicating group splitting
- `training`: Boolean indicating training session
- `remote_attendees`: Boolean indicating remote attendance

## Workflow
[reuse skill: attribute-to-device-mappings | when: large_meeting, presentation, breakout_groups, training, remote_attendees | provides: device mappings]

## Verification
Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success.

## Constraints / Guardrails
- Relies on attribute-to-device-mappings for device selection.
- Assumes `training = false` and `remote_attendees = false` for this scenario.
- No device is tied to more than two attributes.

## Output
Mapped device IDs (`a`, `b`, `c`, `e`, `f`) based on attribute values for large meetings with presentation and breakout groups.
