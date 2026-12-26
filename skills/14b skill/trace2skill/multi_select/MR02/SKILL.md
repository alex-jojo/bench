# Complete skill directory

## File SKILL.md

---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Evaluate each device against the request's attributes using these rules:
- **a (Main lighting)**: Required unless `large_meeting` is true (use decorative lights (y) instead).
- **b (Door occupancy sign)**: Required if `large_meeting` is true.
- **c (Projector)**: Required if `presentation` is true or `training` is true.
- **d (Video conferencing terminal)**: Required if `remote_attendees` is true.
- **e (Lectern amplification)**: Required if `presentation` is true or `training` is true.
- **f (Shared whiteboard link)**: Required if `breakout_groups` is true or (training=true AND remote_attendees=true).
- **x (Background music)**: Never required.
- **y (Decorative lights)**: Required if `large_meeting` is true (replaces main lighting a).

See [references/attribute-device-mappings.md](references/attribute-device-mappings.md) for exact device requirements per attribute condition.

## Procedure

1. Evaluate the five attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`) from the request.
2. Use device-specific applicability rules and [attribute-device mappings](references/attribute-device-mappings.md) to determine required devices strictly based on attribute truth values.
3. Enable devices in this order: door occupancy sign (b) → lighting (a/y) → audiovisual (c/d/e) → shared whiteboard (f).
4. Verify each enable_device call's reward:
   - Reward of 1: device is required and should remain on-list
   - Reward of 0: device is unnecessary and must be excluded
5. Ensure no devices are enabled without matching attribute conditions.
6. Confirm final on-list matches required devices before calling `ready()`.
7. Refer to [references/policy-validation.md](references/policy-validation.md) for edge case resolution.


## File references/attribute-device-mappings.md

---
name: attribute-device-mappings
description: Required devices per attribute condition
---
# Attribute-Device Mappings

**remote_attendees = true**  
- Enable `d` (Video conferencing terminal)

**presentation = true**  
- Enable `c` (Projector), `e` (Lectern amplification)

**training = true**  
- Enable `c` (Projector), `e` (Lectern amplification), `f` (Shared whiteboard link) if breakout_groups=true

**large_meeting = true**  
- Enable `b` (Door occupancy sign), use `y` (Decorative lights) instead of `a` (Main lighting)

**breakout_groups = true**  
- Enable `f` (Shared whiteboard link)

> Note: `x` (Background music) is never required.

## File references/policy-validation.md

# Policy Validation Guide

**Edge Cases:**
- If training=true and breakout_groups=true, ensure f is enabled even if remote_attendees=false.
- If large_meeting=true and remote_attendees=false, a and b must be enabled regardless of training status.
- If remote_attendees=true, d must be enabled even if training=false.

**Validation Steps:**
1. Cross-check device requirements against all attributes.
2. Confirm no conflicting rules apply.
3. Use the on-list to verify compliance before calling ready().

