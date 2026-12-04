# Meeting Room Training Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration for training sessions based on attribute-driven device state rules

## Possible Strategies
1. Evaluate the training attribute as the primary condition for device configuration
2. Apply localized rules from historical data where training was true
3. Verify device states against the initial observation and adjust individually
4. Confirm readiness only when all required devices are on and others are off

## Retrieved Lessons
- **room-configuration-policy**: Provides schema for attribute-driven device state rules
- **multi-select-mr05-r08**: Indicates devices a/b should be on with training+remote_attendees, but not directly applicable here
- **multi-select-mr05-r19**: Suggests devices a/c/e/x should be on when presentation+training are true, but presentation is false in this case
- **multi-select-mr05-r09**: Shows device c is on for large_meetings, but large_meeting is false here

## Execution Checklist
1. Confirm current booking attributes: training=true, others false
2. Check initial on-list: [c, e, f, y]
3. Apply provisional rules for training scenarios:
   - Device c is likely required (based on r09 and r19)
   - Device e may be required (based on r19)
   - Devices f and y may need to be turned off if not explicitly required
4. Adjust devices individually using set_device() calls
5. Verify all required devices are on and non-required devices are off
6. Call ready() when configuration matches target state

## Cautions
- No explicit rules exist for training=true without other attributes
- Device f/y status is ambiguous without direct rule confirmation
- Single episode data may not confirm universal rules
- Must validate against environment feedback during execution

Current observations and environment feedback always override this skill.