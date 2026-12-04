---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Policy Rules

1. **Core Devices**: When `presentation` is true, devices a, b, and c must be on. If `breakout_groups` is true, device d must also be on.
2. **Attribute Combinations**: 
   - When `remote_attendees` is true, activate devices a, b, c, d.
   - When `breakout_groups` is false, deactivate device e.
   - When `large_meeting` is true and `breakout_groups` is true, activate devices d and f.
3. **Exclusions**: Devices x and y must be off when `large_meeting` or `breakout_groups` are true.
4. **Training Adjustment**: Device f is adjusted based on combinations of `remote_attendees` and `training` attributes.

## Guardrails

- Before calling `ready()`, explicitly verify every device in the catalog against the setup policy using the current booking attributes, not just devices observed in the initial state.
- For `breakout_groups` true, devices d and e must be explicitly checked and enabled regardless of other attributes.
- All device-attribute mappings must be explicit (e.g., 'For `remote_attendees`=true, device X must be on and device Y must be off') to eliminate ambiguity.