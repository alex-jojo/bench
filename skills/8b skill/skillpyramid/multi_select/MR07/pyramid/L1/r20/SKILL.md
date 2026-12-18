---
name: multi-select-mr07-r20
description: |
  Skill: Device Selection for Large Meetings with Breakout Groups using shared attribute mappings
---

# Device Selection for Large Meetings with Breakout Groups

## Purpose
Selects required devices for large in-person meetings with breakout groups by reusing attribute-to-device mappings.

## When to Use
When configuring devices for large meetings (`large_meeting = true`) with breakout groups (`breakout_groups = true`) and no remote attendees (`remote_attendees = false`).

## Inputs / Expected Context
- `large_meeting`: Boolean indicating group size
- `breakout_groups`: Boolean indicating group splitting
- `remote_attendees`: Boolean indicating remote attendance (expected false for this configuration)

## Workflow
[reuse skill: attribute-to-device-mappings | when: large_meeting = true and breakout_groups = true | provides: a, b, e, f]
- Enable devices based on attribute values through shared mappings
- Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success

## Verification
Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success.

## Constraints / Guardrails
- Devices are required based on attribute values, not names.
- No device is tied to more than two attributes.
- Unresolved cases for `c` (Projector) and `d` (Video conferencing terminal) remain as per original logic

## Output
Mapped device IDs (`a`, `b`, `e`, `f`) based on attribute values for large meetings with breakout groups.
