---
name: multi-select-mr02-r16
description: |
  Enable devices for large meeting with remote attendees using shared attribute-based rules
---

# Enable Devices for Large Meeting with Remote Attendees

## Purpose
Enable devices a (Main lighting), b (Door occupancy sign), and d (Video conferencing terminal) when `large_meeting` and `remote_attendees` are true, using shared attribute-based rules for b and d.

## When to Use
When a meeting has:
- `large_meeting = true` (explicitly stated large group)
- `remote_attendees = true` (some people joining remotely)

## Inputs / Expected Context
- Task attributes: `large_meeting`, `remote_attendees`
- Shared attribute-based rules for devices b and d via [reuse skill: enable-device-when-attribute | when: `large_meeting` is true | provides: enable device b] and [reuse skill: enable-device-when-attribute | when: `remote_attendees` is true | provides: enable device d]

## Workflow
1. If `large_meeting` is true, enable device a (Main lighting)
2. [reuse skill: enable-device-when-attribute | when: `large_meeting` is true | provides: enable device b]
3. [reuse skill: enable-device-when-attribute | when: `remote_attendees` is true | provides: enable device d]

## Verification
- Confirm device a is enabled when `large_meeting` is true
- Confirm devices b and d are enabled when their respective attributes are true using shared rules
- Ensure no other devices (c, e, f, etc.) are enabled

## Constraints / Guardrails
- Only enable devices a, b, and d based on the given attributes
- Do not enable devices c, e, f, or x
- This skill does not handle `presentation` or `breakout_groups` attributes
- Device b and d enablement strictly follows shared attribute-based rules

## Output
Enabled devices a, b, and d when conditions are met, with no extra devices
