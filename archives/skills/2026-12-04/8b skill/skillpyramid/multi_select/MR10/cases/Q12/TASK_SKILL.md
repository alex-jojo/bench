# Setup Remote Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for remote attendees by adjusting device states according to the booking attributes and ensuring all required devices are on while non-required devices are off.

## Possible Strategies
1. Confirm remote_attendees is true and other attributes (presentation, training, large_meeting, breakout_groups) are false.
2. Ensure devices a, b, and d are on (already on in initial observation).
3. Turn off devices x and y if they are on (based on multi-select-mr10-r20 policy for remote_attendees).
4. Verify all required devices are on and non-required devices are off.
5. Call ready() when configuration is complete.

## Retrieved Lessons
- **multi-select-mr10-r20**: When `remote_attendees` is true, devices `x` and `y` should be off. This aligns with the initial observation where `x` and `y` are already off.
- **activate-a-b-deactivate-y**: Not applicable here since `training` and `breakout_groups` are false.
- **multi-select-mr10-r16**: Confirms devices a, b, d should be on for remote_attendees, which matches the initial state.

## Execution Checklist
- **Confirm remote_attendees is true**: Already satisfied per booking attributes.
- **Verify devices a, b, d are on**: Already on (initial observation).
- **Turn off devices x and y if on**: Already off (not in initial on-list).
- **Check no other devices are on**: Ensure devices like c, f, etc., are off (no action needed as they are not in initial on-list).
- **Call ready()**: All required devices are on, non-required devices are off.

## Cautions
- Assumes device catalog IDs match expected nomenclature (e.g., x, y).
- No action needed for devices not in the initial on-list unless explicitly required by policy.
- If additional devices are found to be on, they should be turned off to comply with remote_attendees setup rules.

Current observations and environment feedback always override this skill.