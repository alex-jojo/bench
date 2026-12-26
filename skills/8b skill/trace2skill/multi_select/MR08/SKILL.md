# Complete skill directory

## File SKILL.md

---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Applicability Rules
- **Video conferencing terminal (d):** Enable if `training` is true (regardless of `remote_attendees`) or `remote_attendees` is true and `training` is false.
- **Projector (c):** Enable if `presentation` is true and `training` is true.
- **Door occupancy sign (b):** Enable if `large_meeting` is true.
- **Shared whiteboard link (f):** Enable if `breakout_groups` is true or `training` is true.
- **Lectern amplification (e):** Enable if `training` is true and `presentation` is true, or if `large_meeting` is true.
- **Main lighting (a):** Always required unless explicitly excluded.
- **Background music (x):** Enable if `large_meeting` is true.
- **Decorative lights (y):** Enable only if the request explicitly mentions ambiance, decoration, or 'decorative' in attributes.

- [Device Applicability Evidence](references/applicability-evidence.md)

## Procedure

### Device Enablement Procedure
1. **Check attributes**: Map `training`, `presentation`, `remote_attendees`, `large_meeting`, and `breakout_groups` to required devices using the catalog.
2. **Enable devices in this order**: 
   - Always enable **a** (Main lighting).
   - Enable **d** (Video conferencing terminal) if `training` is true or `remote_attendees` is true.
   - Enable **f** (Shared whiteboard link) if `breakout_groups` or `training` is true.
   - Enable **c** (Projector) if `presentation` and `training` are both true.
   - Enable **e** (Lectern amplification) if `training` and `presentation` are true, or if `large_meeting` is true.
   - Enable **b** (Door occupancy sign) if `large_meeting` is true.
   - Enable **x** (Background music) if `large_meeting` is true.
3. **Validate final list**: Ensure no device is enabled without meeting its conditions. Call `ready()` only when all required devices are enabled.


## File references/applicability-evidence.md

### Device Applicability Evidence
- **Video conferencing terminal (d):** Required for training sessions (training=true) or remote attendees (remote_attendees=true).
- **Projector (c):** Required for training sessions with presentations (training=true and presentation=true).
- **Door occupancy sign (b):** Required for large meetings (large_meeting=true).
- **Shared whiteboard link (f):** Required for breakout groups (breakout_groups=true) or training sessions (training=true).
- **Lectern amplification (e):** Required for training sessions with presentations (training=true and presentation=true) or large meetings (large_meeting=true).
- **Main lighting (a):** Always required unless explicitly excluded.
- **Background music (x):** Required for large meetings (large_meeting=true).
- **Decorative lights (y):** Required only if ambiance/decoration is explicitly requested.

