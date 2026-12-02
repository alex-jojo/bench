# Room Setup for Large Training Meeting with Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a large training session with breakout groups and remote attendees by adjusting device states according to the venue's fixed setup policy.

## Possible Strategies
1. Activate required devices for large meetings, training, and remote attendees
2. Deactivate non-essential devices for breakout groups
3. Verify device states against policy requirements
4. Confirm room readiness by calling ready()

## Retrieved Lessons
- **Training, large meetings, and remote attendees** require devices d, e, f, and x to be on (from multi-select-mr02-r06)
- **Breakout groups** require devices f and y to be off (from multi-select-mr02-r04)
- **Remote attendees and large meetings** require devices a and b to be on (from multi-select-mr02-r18)
- **Large meetings** require device c to be off (from multi-select-mr02-r05)

## Execution Checklist
1. **Check device states**:
   - Confirm current on-list: x, y
   - Verify devices a, b, d, e, f should be on
   - Verify devices c, y should be off

2. **Adjust devices one at a time**:
   - Set device a to on (required for remote attendees and large meetings)
   - Set device b to on (required for remote attendees and large meetings)
   - Set device d to on (required for large meetings and training)
   - Set device e to on (required for training)
   - Set device f to on (required for breakout groups)
   - Set device c to off (not required for large meetings)
   - Set device y to off (not required for breakout groups)

3. **Confirm readiness**:
   - Call ready() when all required devices are on and others are off
   - Ensure no additional devices need adjustment based on policy

## Cautions
- This skill assumes device catalog mappings from retrieved skills
- Verify device states after each set_device call
- The policy may require additional devices not mentioned in the retrieved skills
- Always check the updated on-list after each device adjustment

Current observations and environment feedback always override this skill.