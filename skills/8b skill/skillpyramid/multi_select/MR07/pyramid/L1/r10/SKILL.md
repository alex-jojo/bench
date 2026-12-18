---
name: multi-select-mr07-r10
description: |
  Skill for enabling devices in training sessions with remote attendees using shared mappings
---

# Device Enablement for Training with Remote Attendees

## Purpose
Enables required devices for training sessions with remote attendees using shared attribute-to-device mappings.

## When to Use
When configuring devices for a training session where remote attendees are present.

## Inputs / Expected Context
- `training`: Boolean indicating training session
- `remote_attendees`: Boolean indicating remote attendance

## Workflow
[reuse skill: attribute-to-device-mappings | when: training is true and remote_attendees is true | provides: device mappings for training and remote attendees]

## Verification
Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success.

## Constraints / Guardrails
- Relies on shared attribute-to-device mappings for device requirements.
- No device enablement logic implemented locally; fully delegates to shared skill.

## Output
Mapped device IDs (`d`, `e`, and others as per attribute-to-device-mappings) based on training and remote attendees attributes.
