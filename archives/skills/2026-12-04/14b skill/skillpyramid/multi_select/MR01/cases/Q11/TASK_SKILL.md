# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room-configuration for bookings with breakout groups, large meetings, presentations, remote attendees, and training sessions.

## Possible Strategies
Evaluate booking attributes against historical patterns to determine required device states. Adjust devices sequentially based on attribute-device mappings identified in prior episodes.

## Retrieved Lessons
- From multi-select-mr01-r20: Breakout groups (true) require devices a, c, e to be on and x, y to be off. Training/presentation may also involve a, c, e.
- From multi-select-mr01-r19: When presentation, training, large_meeting, and breakout_groups are all true, devices a, c, e should be on while d, f, y should be off.
- From multi-select-mr01-r15: Remote attendees and training sessions may involve activating devices a, b, e while deactivating f, x.

## Execution Checklist
1. **Initial State Check**: Confirm current on-list contains x, y (from observation).
2. **Device Adjustment**:
   - Turn off devices x and y (required when breakout_groups is true).
   - Turn on devices a, b, c, e (required for breakout_groups, large_meeting, presentation, training).
3. **Final Verification**: Ensure all required devices are on and others are off.
4. **Confirm Readiness**: Call ready() when target state is achieved.

## Cautions
- Requires explicit device-catalog knowledge not present in current context.
- Assumes fixed policy rules not explicitly documented in the task description.
- Limited historical data may lead to incomplete device-state determination.
- Single episode examples cannot confirm always/never rules for devices.

Current observations and environment feedback always override this skill.