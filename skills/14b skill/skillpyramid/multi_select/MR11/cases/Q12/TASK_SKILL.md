# Meeting Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure room devices are configured according to venue policy for bookings with remote attendees, using device catalog and booking attributes.

## Possible Strategies
Evaluate booking attributes to determine required device states. Adjust switches one at a time based on policy rules, prioritizing remote_attendees condition. Confirm readiness when target configuration is achieved.

## Retrieved Lessons
- multi-select-mr11-r07: When remote_attendees is true, device y should be off if large_meeting is also true. Not applicable here since large_meeting is false.
- multi-select-mr11-r16: When presentation and remote_attendees are true, devices a, b, c, d should be on. Not applicable here since presentation is false.
- multi-select-mr11-r19: When training and breakout_groups are true, delegate to breakout-group configuration. Not applicable here since both are false.

## Execution Checklist
1. Confirm current booking attributes: remote_attendees is true, others are false.
2. Check if any policy rules apply to remote_attendees alone. No specific rules found in retrieved skills.
3. Verify current device states: a, b, d are on (matches initial observation).
4. Since no rules require changes for remote_attendees alone, confirm room is ready with current configuration.

## Cautions
- No specific rules for remote_attendees alone; assume current state is correct if no rules apply.
- Avoid applying breakout_group logic when attribute is false.
- Ensure device catalog alignment with policy requirements.

Current observations and environment feedback always override this skill.