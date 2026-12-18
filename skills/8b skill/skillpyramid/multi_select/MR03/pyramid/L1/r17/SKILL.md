---
name: device-requirements-based-on-attribute-specific-triggers
description: |
  A reusable rule set for enabling devices based on attribute-specific conditions
---

# Device Requirements Based on Attribute-Specific Triggers

## Purpose
Enables devices conditionally based on attribute values, forming a reusable rule set for device configuration.

## When to Use
- When configuring room devices based on meeting attributes like `remote_attendees`, `breakout_groups`, `presentation`, `training`, and `large_meeting`.

## Inputs / Expected Context
- `remote_attendees` (boolean): Indicates if attendees join remotely.
- `breakout_groups` (boolean): Indicates if attendees split into smaller groups.
- `presentation` (boolean): Indicates if a presentation is planned.
- `training` (boolean): Indicates if a training session is planned.
- `large_meeting` (boolean): Indicates if the group is described as large.

## Workflow
1. [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: `remote_attendees = true` | provides: Video conferencing terminal (d)]
2. [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: `training = true` | provides: Main lighting (a), Door occupancy sign (b), Lectern amplification (e)]
3. [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: `breakout_groups = true` | provides: Shared whiteboard link (f)]
4. [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: `presentation = true` | provides: Projector (c)]

## Verification
- Confirm devices are enabled only when their corresponding attribute conditions are met.
- Validate that no unnecessary devices are included in the final setup.

## Constraints / Guardrails
- Each device is tied to up to two attributes (e.g., `large_meeting` and `training` for main lighting).
- Devices not tied to any attribute are excluded unless explicitly required by policy.
- The fixed setup policy applies only to devices explicitly linked to attributes.

## Output
- A list of enabled devices matching the attribute-specific conditions for the meeting configuration.
