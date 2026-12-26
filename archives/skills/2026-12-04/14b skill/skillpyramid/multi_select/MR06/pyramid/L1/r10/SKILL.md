---
name: multi-select-mr06-r10
description: |
  Configure devices based on training and remote_attendees attributes with breakout group integration
---

# Training and Remote Attendees Device Configuration

## Purpose
Ensure device `d` is off when both `training` and `remote_attendees` are true, leveraging breakout group configuration rules where applicable

## When to Use
When `training` is true and `remote_attendees` is true, especially in conjunction with `breakout_groups` being true

## Inputs / Expected Context
- Current booking attributes (`training`, `remote_attendees`, `breakout_groups`)
- Initial device state (on-list)
- Policy rules for breakout group device configuration

## Workflow
1. Check if `training` and `remote_attendees` are both true
2. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device configuration]
3. If `breakout_groups` is also true, apply the breakout group configuration which includes turning off device `d` as part of its rules
4. If `breakout_groups` is false, directly ensure device `d` is off

## Verification
Confirm that:
- Device `d` is off when both `training` and `remote_attendees` are true
- If `breakout_groups` is true, all breakout group configuration rules are applied
- No conflicting device states exist

## Constraints / Guardrails
- This skill is a subset of full room setup policies
- Device configurations depend on combinations of up to two attributes
- Cannot be used independently of other setup rules

## Output
A device configuration state that satisfies both the training/remote attendees requirements and breakout group configuration rules when applicable
