# Conditional Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device-configuration for meeting rooms based on booking attributes (e.g., remote_attendees, presentation, training, etc.)

## Possible Strategies
1. Analyze current booking attributes (remote_attendees = true, others = false)
2. Apply attribute-specific rules from historical data:
   - When remote_attendees is true, devices b and d must be on (per multi-select-mr12-r20)
   - Devices not required by active attributes (a, x, f, y) must be off
3. Adjust devices one at a time to target states
4. Confirm all required devices are on and others are off
5. Call ready() when configuration is complete

## Retrieved Lessons
- From multi-select-mr12-r20: When remote_attendees is true, devices b and d must be on. Devices f, x, y should be off if breakout_groups is true (not applicable here).
- From multi-select-mr12-r16: When presentation is true and remote_attendees is true, a, b, c, d should be on. Since presentation is false here, this rule does not apply.
- From multi-select-mr12-r17: When presentation, remote_attendees, and large_meeting are all true, a, b, d must be on. Since large_meeting is false here, this rule does not apply.

## Execution Checklist
1. Verify initial state: devices a and x are on, others are off
2. Turn off device a (required by remote_attendees? No - only b and d are required)
3. Turn off device x (not required by any active attribute)
4. Turn on device b (if not already on)
5. Turn on device d (if not already on)
6. Confirm all required devices (b, d) are on and others (a, x, f, y) are off
7. Call ready() to confirm room setup

## Cautions
- Only remote_attendees is true; other attributes (presentation, training, large_meeting, breakout_groups) are false
- Ensure no device is left in an unintended state (e.g., x must be off even though it was initially on)
- Follow policy limits: each device can be required by up to two attributes (only remote_attendees applies here)
- Avoid exceeding 12 total calls (current calls_left = 12)

Current observations and environment feedback always override this skill.