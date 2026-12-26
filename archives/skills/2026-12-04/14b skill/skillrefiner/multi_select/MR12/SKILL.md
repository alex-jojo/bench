---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

**Policy Rules:**
1. **Breakout Groups:** Device 'f' must be on if breakout_groups is true, and off if breakout_groups is false.
2. **Presentation Mode:** When presentation is true:
   - Ensure devices a, b, c, d, e are on and x is off.
   - If remote_attendees or large_meeting is also true, adjust additional devices as needed.
3. **Training Sessions:** If both presentation and training are true:
   - Devices a, b, and c must be on.
   - All other devices must be off.
4. **Large Meetings:** Devices d and e must be on for large_meeting events.
5. **Remote Attendance:** Devices a and b must be activated during training or remote_attendees scenarios.

**Validation Requirements:**
- Before calling ready(), explicitly verify each device against the setup policy using the current booking attributes to ensure all required devices are on and all others are off.
- Reserve one final call to ready() only after achieving the target device state with complete compliance to all policy rules.