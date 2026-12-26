# Complete skill directory

## File SKILL.md

---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Use these conditions:
- **Training**: When `training` is true, always turn on devices 'a' and 'b' (even if initially off).
- **Breakout groups**: When `breakout_groups` is true, keep devices 'e' and 'f' on.
- **Remote attendees**: If `remote_attendees` is true, ensure device 'f' is off.
- **Presentation**: When `presentation` is true, activate projector (device 'a').
- **Large meeting**: When `large_meeting` is true, enable devices 'c' (speakers) and 'e' (displays).
- **Device 'y'**: If initially on but policy requires off, explicitly turn it off.
- **Device 'd'**: On if `breakout_groups` or `remote_attendees` is true.
- **Device 'c'**: Always off unless `training` is true.
- **Device 'f'**: On if `remote_attendees` or `large_meeting` is true.

### Attribute Prioritization
- Large_meeting overrides breakout_groups.
- Presentation/training require shared devices.
- Remote_attendees necessitate additional audiovisual support.

## Procedure
See [references/applicability-evidence.md](references/applicability-evidence.md) for attribute prioritization rules.

Read the current task, apply the policy, and use the available tools to finish.

1. **Verify initial states**: Turn off devices that are on but should be off (e.g., device 'c', 'y').
2. **Check booking attributes**: Apply these rules:
   - If `training` is true, turn on devices 'a' and 'b'.
   - If `breakout_groups` is true, keep devices 'e' and 'f' on.
   - If `remote_attendees` is true, turn off device 'f'.
   - If `presentation` is true, activate device 'a'.
   - If `large_meeting` is true, enable devices 'c' and 'e'.
3. **Use tools**: Call `set_device` for each required switch, confirming the final state with `ready()` updates.
4. **Finalize**: Call `ready()` only when all required devices match policy and others are off.


## New Section

## Final Verification
Confirm the room meets all requirements by:
- Checking devices match the target state
- Ensuring no unnecessary devices are on
- Validating against attribute combinations

## File references/applicability-evidence.md

---
name: applicability-evidence
description: Rules for device requirements based on booking attributes
---
## Training/Large Meeting
When both `training` and `large_meeting` are true, devices 'a' and 'b' must be on to support training resources and accommodate group size.
## Remote Attendees
If `remote_attendees` is true, device 'f' must be off to avoid redundancy. Always verify initial device states and correct any mismatches before finalizing.

### Attribute Interaction Prioritization
- Large_meeting > breakout_groups
- Presentation/training require shared devices
- Remote_attendees necessitate additional audiovisual support

**Example**: When large_meeting is true, enable projectors even if breakout_groups is false.

