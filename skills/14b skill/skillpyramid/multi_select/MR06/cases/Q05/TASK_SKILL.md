# Meeting Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with remote attendees using attribute-driven rules from the venue's fixed setup policy.

## Possible Strategies
1. Evaluate booking attributes to determine required device states
2. Apply breakout group configuration rules if applicable
3. Ensure devices not required by policy are turned off
4. Verify final state matches policy requirements

## Retrieved Lessons
- breakout-group-device-configuration: Provides attribute-based device configuration logic for breakout groups
- multi-select-mr06-r05: Demonstrates handling of remote attendees with presentation requirements
- multi-select-mr06-r10: Shows attribute combination evaluation methods for training and remote attendees

## Execution Checklist
1. Confirm current booking attributes: remote_attendees=true, other attributes false
2. Check if large_meeting is false (requires x and y to be off)
3. Turn off device x if it's currently on
4. Verify no other devices need adjustment based on current attribute combination
5. Ensure all required devices are on (none identified in this scenario)
6. Call ready() when all policy requirements are met

## Cautions
- Requires explicit device-to-attribute mappings not fully provided in context
- Assumes default policy when multiple attribute combinations are possible
- Must avoid applying breakout group rules when breakout_groups is false
- Only one device (x) needs adjustment in this specific scenario

Current observations and environment feedback always override this skill.