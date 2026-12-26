---
name: multi-select-mr10-r12
description: |
  Provisional Skill for Device Setup with Reuse
---

# Provisional Skill for Device Setup with Reuse

## Purpose
Provisional rule-based device setup for training, presentation, and remote attendee scenarios with explicit reuse of atomic capabilities.

## When to Use
Triggered when any of the following conditions are met:
- `training = true` (requires specific devices)
- `presentation = true` (requires specific devices)
- `remote_attendees = true` (requires video conferencing terminal)

## Inputs / Expected Context
- Request attributes: `training`, `presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`
- Device catalog with IDs: a, b, c, d, e, f, x, y

## Workflow
1. **Training Sessions** (`training = true`):
   - Enable devices `b` (Door occupancy sign) and `a` (Main lighting)
   - [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: device d enabled]
   - If `presentation = true`, also enable `c` (Projector) and `e` (Lectern amplification)

2. **Presentations** (`presentation = true`):
   - Enable devices `c` (Projector) and `e` (Lectern amplification)
   - [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: device d enabled]

3. **Remote Attendees** (`remote_attendees = true`):
   - [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: device d enabled]

4. Confirm final on-list contains exactly required devices using `ready()`

## Verification
- Confirm device `d` appears in the final on-list when `remote_attendees = true`
- Ensure devices `a`, `b`, `c`, `e` are only enabled when explicitly triggered by their respective conditions
- Validate no extra devices appear in the on-list

## Constraints / Guardrails
- Device `d` is **only** enabled when `remote_attendees = true`
- Devices `a`, `b`, `c`, `e` are **only** enabled when explicitly triggered by their respective conditions
- Does not consider `large_meeting` or `breakout_groups` attributes
- Must not combine device-enabling rules from different contexts

## Output
Final on-list containing:
- `a`, `b` when `training = true`
- `c`, `e` when `presentation = true`
- `d` when `remote_attendees = true`
- No extra devices
