---
name: multi-select-mr07-r16
description: |
  Configures devices for large in-person meetings with presentations using shared attribute-to-device mappings
---

# Device Requirements for Large In-Person Meetings with Presentations

## Purpose
Configures room devices based on meeting attributes using shared attribute-to-device mappings to ensure proper setup for large in-person presentations.

## When to Use
When setting up a large in-person meeting with presentations and no remote attendees. This skill applies only to meetings where `large_meeting = true`, `presentation = true`, and `remote_attendees = false`.

## Inputs / Expected Context
- `large_meeting`: Boolean indicating group size
- `presentation`: Boolean indicating presentation needs
- `remote_attendees`: Boolean indicating remote attendance (must be false for this skill)

## Workflow
[reuse skill: attribute-to-device-mappings | when: large_meeting = true and presentation = true and remote_attendees = false | provides: device requirements for large in-person presentations]

## Verification
Confirm that devices `a` (Main lighting), `b` (Door occupancy sign), `c` (Projector), and `e` (Lectern amplification) are enabled through observation rewards and final `ready()` success. Video conferencing terminal `d` and shared whiteboard link `f` should remain off.

## Constraints / Guardrails
- Only applies to large in-person meetings (`large_meeting = true`) with presentations (`presentation = true`) and no remote attendees (`remote_attendees = false`).
- Training sessions and breakout groups are explicitly excluded.
- Relies on shared attribute-to-device mappings for device selection.

## Output
Enabled devices `a`, `b`, `c`, and `e` based on `large_meeting` and `presentation` attributes. Devices `d` and `f` remain off due to attribute constraints.
