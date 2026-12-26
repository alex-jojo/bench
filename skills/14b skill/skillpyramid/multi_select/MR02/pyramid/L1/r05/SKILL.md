---
name: multi-select-mr02-r05
description: |
  Training-specific device configuration with shared attribute-based enables
---

# Training Session Device Configuration

## Purpose
Enable devices for training sessions, delegating attribute-driven enables to a shared skill and adding training-specific lighting control.

## When to Use
For training sessions with presentations, remote attendees, or large groups, where:
- `presentation` = true
- `remote_attendees` = true
- `training` = true
- `large_meeting` may be true

## Inputs / Expected Context
- Task attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`
- No prior device state (all start off)

## Workflow
1. [reuse skill: enable-device-when-attribute | when: attribute conditions met | provides: device enablement based on remote_attendees/presentation/large_meeting/breakout_groups]
2. If `training` is true, explicitly enable device a (Main lighting) for visibility during instruction

## Verification
- Confirm devices d, c, b, f are enabled per attribute conditions (delegated to shared skill)
- Verify device a is enabled when `training` = true
- Ensure no extraneous devices are enabled

## Constraints / Guardrails
- Only enables devices explicitly required by training context
- Does not handle breakout groups (f) unless `breakout_groups` = true
- Main lighting (a) is only enabled during training sessions

## Output
Complete device configuration including:
- Attribute-driven enables (d, c, b, f) via shared skill
- Training-specific main lighting (a) when required
