---
name: multi-select-mr03-r14
description: |
  Determines device requirements for small groups with breakout groups, delegating to a reusable attribute-based rule set
---

# Multi-Select MR03 R14

## Purpose
Identifies required devices for small group meetings with breakout groups by leveraging attribute-based device rules.

## When to Use
- When configuring devices for small groups (large_meeting = false) with breakout groups (breakout_groups = true) and no remote attendees (remote_attendees = false).

## Inputs / Expected Context
- `breakout_groups = true`
- `large_meeting = false`
- `remote_attendees = false`
- `presentation = false`
- `training = false`

## Workflow
1. [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: breakout_groups = true, large_meeting = false, remote_attendees = false, presentation = false, training = false | provides: attribute-driven device configuration]
2. Enables **shared whiteboard link (f)** via breakout_groups trigger
3. Evaluates lighting requirements using the shared rule set

## Verification
- Confirm only **shared whiteboard link (f)** is enabled when breakout_groups = true and other attributes are false
- Validate no additional devices are included beyond the shared rule set's output

## Constraints / Guardrails
- Relies on the shared rule set for device logic
- Maintains the original small group context constraints
- Does not enable devices outside the shared rule set's scope

## Output
- A list containing only **shared whiteboard link (f)** when breakout_groups = true and other attributes are false
