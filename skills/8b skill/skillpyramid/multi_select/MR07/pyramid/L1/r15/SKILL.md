---
name: multi-select-mr07-r15
description: |
  Provisional Skill: Device Requirements for Training with Presentation and Breakout Groups
---

# Provisional Skill: Device Requirements for Training with Presentation and Breakout Groups

## Purpose
Determines device requirements for training sessions with presentation and breakout groups by reusing core attribute-to-device mappings.

## When to Use
When configuring devices for **training sessions** with **presentation** and **breakout groups**, where all attendees are **in-person** (`remote_attendees = false`).

## Inputs / Expected Context
- `training`: Boolean indicating training session
- `presentation`: Boolean indicating presentation needs
- `breakout_groups`: Boolean indicating group splitting
- `remote_attendees`: Boolean indicating remote attendance

## Workflow
[reuse skill: attribute-to-device-mappings | when: training = true and remote_attendees = false | provides: core device mappings]

## Verification
Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success.

## Constraints / Guardrails
- Relies on `attribute-to-device-mappings` for device logic; retains ambiguity around `y` (Decorative lights).
- Requires `training = true` and `remote_attendees = false` to activate mappings.

## Output
Mapped device IDs (`a`, `b`, `c`, `e`, `f`) for training sessions with in-person attendees, presentations, and breakout groups.
