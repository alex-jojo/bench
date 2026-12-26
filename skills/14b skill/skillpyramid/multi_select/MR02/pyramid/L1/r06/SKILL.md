---
name: multi-select-mr06-delegated
description: |
  Device Configuration for Training Sessions (with shared device logic)
---

# Device Configuration for Training Sessions (with shared device logic)

## Purpose
Configure devices for training sessions by combining shared attribute-based enablement with training-specific rules.

## When to Use
When a training session requires:
- `training` = true
- Optional attributes: `large_meeting`, `presentation`, `remote_attendees`, `breakout_groups`

## Inputs / Expected Context
- Task attributes: `training`, `large_meeting`, `presentation`, `remote_attendees`, `breakout_groups`
- Device catalog: a (Main lighting), b (Door occupancy sign), c (Projector), d (Video conferencing terminal), e (Lectern amplification), f (Shared whiteboard link)

## Workflow
1. [reuse skill: enable-device-when-attribute | when: attributes match | provides: shared device enablements]
2. If `training` is true → enable device `e` (Lectern amplification)
3. If `large_meeting` and `training` are both true → enable device `a` (Main lighting)

## Verification
- Confirm shared devices (`b`, `c`, `d`, `f`) match their attribute conditions via the reused skill
- Confirm `e` is enabled ⇔ `training` is true
- Confirm `a` is enabled ⇔ `large_meeting` and `training` are both true

## Constraints / Guardrails
- Training-specific rules (devices `e` and `a`) only apply when `training` is true
- Shared device logic operates independently of training status
- `remote_attendees` and `breakout_groups` are handled by the shared skill

## Output
A list of enabled devices including:
- Shared devices based on attributes (`b`, `c`, `d`, `f`) via reused logic
- Training-specific devices (`e`, `a` when conditions met)
