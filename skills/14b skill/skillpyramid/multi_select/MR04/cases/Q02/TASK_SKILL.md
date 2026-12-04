# Meeting Room Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a presentation meeting with no remote attendees, no training, no large group, and no breakout groups

## Possible Strategies
Evaluate device requirements based on the single active attribute (presentation: true). Follow patterns from similar scenarios in retrieved skills where presentation is true and other attributes are false.

## Retrieved Lessons
- From multi-select-mr04-r10: When presentation is true, devices a, b, d, and f should be on. However, this scenario does not include breakout groups, so f may not be required here.
- From multi-select-mr04-r09: Presentation with large meetings requires a, b, e on and d, x off. But large_meeting is false in this case.
- From multi-select-mr04-r15: When presentation is true with other attributes false, devices a, b, e should be on and x off. However, this scenario includes training and large_meeting which are false here.

## Execution Checklist
1. Check current on-list: devices a, b, d, e are on
2. Based on presentation: true, determine required devices:
   - Devices a, b, d are likely required for presentations
   - Device e is not required for this configuration
3. Turn off device e using set_device("e", false)
4. Verify the on-list matches [a, b, d]
5. Call ready() when all required devices are on and others are off

## Cautions
- Device f may be required if breakout_groups is true, but it's false in this case
- Device e is currently on but should be turned off for this presentation setup
- Ensure no other devices are unexpectedly on (e.g., x, y, etc.)
- The policy may require additional devices not mentioned in the current observation

Current observations and environment feedback always override this skill.