---
name: multi-select-mr03-r07
description: |
  Skill for training sessions with in-person attendees, delegating device requirements to attribute-based rules
---

# Device Requirements for Training Sessions with In-Person Attendees

## Purpose
Configures room devices for training sessions with in-person attendees using attribute-based rules.

## When to Use
- When setting up rooms for training sessions (`training = true`) with all attendees present (`remote_attendees = false`).

## Inputs / Expected Context
- `training` (boolean): Indicates if a training session is planned.
- `remote_attendees` (boolean): Indicates if attendees join remotely (always `false` for this skill).
- `presentation` (boolean): Indicates if a presentation is planned.
- `large_meeting` (boolean): Indicates if the group is described as large.

## Workflow
[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: training = true and remote_attendees = false | provides: attribute-driven device configuration]

## Verification
- Confirm devices are enabled based on `training = true` and `remote_attendees = false`.
- Validate that no devices are included outside the shared rule set.

## Constraints / Guardrails
- Relies on the shared rule set for attribute-based device logic.
- Excludes remote conferencing devices (`d`) due to `remote_attendees = false`.
- Preserves training-specific lighting rules from the shared skill.

## Output
- A list of enabled devices matching training session requirements with in-person attendance.
