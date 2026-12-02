# Complete skill directory

## File SKILL.md

---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Devices are determined by five attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`. Use these to evaluate device states systematically. Check for overlapping attributes (e.g., presentation + training) and prioritize devices affected by multiple factors. For detailed attribute-to-device mappings, see [references/applicability-evidence.md](references/applicability-evidence.md).

### Device Conditions
- **Device c**: Required if training: true (must be on); never required if training: false.
- **Device x**: Required if remote_attendees: true (must be on); also required if training: true.
- **Devices a/b**: Turn off if large_meeting: true AND breakout_groups: true; leave as-is otherwise. If training: true, always on.
- **Device d/e/f**: Required if remote_attendees: true AND training: true (must be on).
- **Device y**: On only if presentation: true or breakout_groups: true.
- Breakout groups require devices d and x to be on.
- Large meetings need devices a and b to be on.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check `training` attribute first. Activate 'a' and 'b' if true, deactivate others as needed.
2. Verify devices that start in the wrong state (e.g., 'f' and 'y' in R04) and correct them.
3. Check `remote_attendees`, `large_meeting`, and `breakout_groups` flags. Use set_device to enable 'd', 'e', 'f', and 'x' if conditions apply.
4. Activate display devices for presentations if `presentation` is true.
5. Deactivate secondary devices when breakout groups are false.
6. Call `ready()` only after all required devices are on and others are off.


## File references/applicability-evidence.md

## Applicability Evidence
- **Training**: Devices 'a' and 'b' must be on (never off); all others off.
- **Remote Attendees**: Device 'c' on, 'f' off.
- **Large Meeting + Breakout Groups**: Devices 'd', 'e', 'f', 'x' on; 'a'/'b' off.
- **Presentation**: Display devices on.
- **Breakout Groups**: Devices 'd' and 'x' on; 'y' remains on.
- **Initial State Correction**: Always fix devices in incorrect states first (critical for R04 success).

