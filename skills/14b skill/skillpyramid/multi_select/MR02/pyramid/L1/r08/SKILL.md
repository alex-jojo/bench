---
name: multi-select-mr02-r08
description: |
  Provisional Skill for Instance R08 with Shared Device Logic
---

# Provisional Skill for Instance R08

## Purpose
Provision devices for training sessions with remote attendees and large meetings, delegating attribute-based device enables to a shared skill.

## When to Use
When handling training sessions with:
- `training=true` and `remote_attendees=true` (enables e)
- `large_meeting=true` (enables a and delegates b to shared logic)

## Inputs / Expected Context
- Task attributes: `training`, `remote_attendees`, `large_meeting`
- Device catalog: a (Main lighting), b (Door occupancy sign), e (Lectern amplification)

## Workflow
1. If `training=true` and `remote_attendees=true`, enable device e (Lectern amplification).
2. If `remote_attendees=true`, [reuse skill: enable-device-when-attribute | when: remote_attendees=true | provides: enable device d].
3. If `large_meeting=true`, enable device a (Main lighting).
4. If `large_meeting=true`, [reuse skill: enable-device-when-attribute | when: large_meeting=true | provides: enable device b].

## Verification
- Confirm e is enabled when `training=true` and `remote_attendees=true`.
- Confirm a is enabled when `large_meeting=true`.
- Confirm d is enabled ⇔ `remote_attendees=true` (via shared logic).
- Confirm b is enabled ⇔ `large_meeting=true` (via shared logic).

## Constraints / Guardrails
- Only enables e when `training=true` and `remote_attendees=true`.
- Only enables a when `large_meeting=true`.
- Relies on shared logic for d and b, which may have additional attribute constraints.

## Output
Devices a, b, d, e enabled based on training, remote_attendees, and large_meeting attributes.
