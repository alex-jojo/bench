---
name: multi-select-mr02-r01
description: |
  Provisional Skill for Instance R01 with shared device logic
---

# Provisional Skill for Instance R01

## Purpose
Enable devices based on meeting attributes while maintaining task-specific requirements for lighting and amplification.

## When to Use
When a meeting has:
- `presentation` = true (requires projector and lectern amplification)
- `remote_attendees` = true (requires video conferencing)
- `large_meeting` = true (requires door occupancy sign)
- `training` = false
- `breakout_groups` = false

## Inputs / Expected Context
- Task attributes: `presentation`, `remote_attendees`, `large_meeting`
- Context: Non-training session with no breakout groups

## Workflow
1. [reuse skill: enable-device-when-attribute | when: attribute conditions met | provides: device enablement based on attributes]
2. Enable device a (Main lighting) unconditionally
3. Enable device e (Lectern amplification) when `presentation` is true

## Verification
- Confirm devices d, c, b, f are enabled per attribute conditions
- Verify device a is always enabled
- Confirm device e is enabled ⇔ `presentation` is true

## Constraints / Guardrails
- Device a must be enabled regardless of other conditions
- Device e is only required for presentations
- This skill does not handle `training` or `breakout_groups` scenarios

## Output
Complete device set including:
- Shared devices (d, c, b, f) per attributes
- Mandatory main lighting (a)
- Presentation-specific lectern amplification (e)
