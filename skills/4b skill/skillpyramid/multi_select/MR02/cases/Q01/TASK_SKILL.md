# Setup Meeting Room with No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room when no attributes are active, ensuring no unnecessary devices are enabled and confirming the room is ready with an empty on-list.

## Possible Strategies
1. Verify all attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false.
2. Apply the venue's fixed setup policy, which may require default devices even when attributes are inactive.
3. Confirm the room is ready with an empty on-list, as no attributes mandate device enablement.

## Retrieved Lessons
- **multi-select-mr02-r17**: Standard devices (a, b) are enabled for all meetings, but this applies when attributes are active.
- **multi-select-mr02-r03**: For small, in-person meetings, a and b are standard, but this is overridden by the fixed policy when attributes are inactive.
- **multi-select-mr02-r10**: Failed tasks highlight risks of enabling unnecessary devices (e, x) when attributes are false.

## Execution Checklist
- **Check attributes**: Confirm all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false.
- **Apply fixed policy**: If the venue's fixed policy requires default devices (e.g., a, b), enable them. Otherwise, leave all devices off.
- **Call ready()**: Submit the on-list as empty to confirm the room is ready. Ensure no devices are enabled unless explicitly required by the fixed policy.

## Cautions
- **Fixed policy ambiguity**: The venue's fixed setup policy may require devices even when attributes are inactive. Verify with environment feedback.
- **Avoid unnecessary enables**: Enabling devices like e (Lectern amplification) or x (Background music) when attributes are false may cause failure.
- **Confirm empty on-list**: Only call `ready()` when the on-list is exactly empty, as the policy requires precise device enablement.

Current observations and environment feedback always override this skill.