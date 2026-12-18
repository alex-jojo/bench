---
name: device-enablement-for-training-with-large-groups-and-presentations
description: |
  Enables devices for training sessions using attribute-to-device mappings
---

# Device Enablement for Training Sessions with Large Groups and Presentations

## Purpose
Enables devices for training sessions by reusing attribute-to-device mappings to determine required equipment based on meeting attributes.

## When to Use
When configuring devices for a training session with large groups and/or presentations. This skill delegates to a shared mapping logic for device selection.

## Inputs / Expected Context
- `training`: Boolean indicating training session
- `presentation`: Boolean indicating presentation needs
- `large_meeting`: Boolean indicating group size
- `remote_attendees`: Boolean indicating remote attendance
- `breakout_groups`: Boolean indicating group splitting

## Workflow
[reuse skill: attribute-to-device-mappings | when: training = true | provides: device enablement based on attributes]

## Verification
Confirm devices are enabled through observation rewards and final `ready()` success. The shared skill's workflow ensures proper device selection based on attributes.

## Constraints / Guardrails
- Delegates entirely to the shared attribute-to-device-mappings skill for device selection.
- No standalone device enablement logic remains in this skill.
- Training requires audio/visual support (devices `c` and `e`) even without explicit presentation.

## Output
Mapped device IDs (`a`, `b`, `c`, `d`, `e`, `f`) based on attribute values through the shared skill's logic.
