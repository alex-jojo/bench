---
name: multi-select-mr06-r16
description: |
  Enable devices for training with breakout groups using atomic device rules
---

# Enable Devices for Training with Breakout Groups

## Purpose
Delegate device enablement for training sessions with breakout groups to a reusable atomic skill that handles attribute-driven device activation.

## When to Use
Triggered when both `training` and `breakout_groups` attributes are true.

## Inputs / Expected Context
- Booking attributes: `training` = true, `breakout_groups` = true
- Device catalog: `c` (Projector), `f` (Shared whiteboard link)

## Workflow
1. [reuse skill: device-enablement-attributes | when: `training` and `breakout_groups` are true | provides: enable `c` and `f`]
2. Confirm the on-list includes `c` (Projector) and `f` (Shared whiteboard link) via the reused skill's logic.

## Verification
- Ensure `c` and `f` are enabled only when both `training` and `breakout_groups` are true.
- Verify no additional devices are enabled beyond those managed by the reused skill.

## Constraints / Guardrails
- This skill assumes `device-enablement-attributes` correctly implements rules for `c` and `f` under these conditions.
- Does not handle device disablement or unrelated attributes.

## Output
A complete on-list containing `c` (Projector) and `f` (Shared whiteboard link) when both `training` and `breakout_groups` are true.
