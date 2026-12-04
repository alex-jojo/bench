# Room Setup for Presentation Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure the room is configured correctly for a presentation booking, verifying that all required devices are on and non-required devices are off.

## Possible Strategies
1. Analyze booking attributes to determine required device states.
2. Compare current on-list with target states.
3. Adjust devices as needed.
4. Confirm readiness via ready() call.

## Retrieved Lessons
- **breakout-group-device-control**: Ensures devices **a** and **b** are on when `breakout_groups` is true. However, since `breakout_groups` is false in this case, this rule does not apply directly.
- **multi-select-mr02-r10**: Requires `presentation`, `large_meeting`, and `breakout_groups` all true. Since `large_meeting` and `breakout_groups` are false, this rule does not apply.
- **multi-select-mr02-r09**: Handles scenarios with `presentation` and `large_meeting` true but excludes `breakout_groups` true. Since `large_meeting` is false, this rule does not apply.
- **multi-select-mr02-r17**: Applies when `presentation`, `remote_attendees`, and `large_meeting` are all true. Since `remote_attendees` and `large_meeting` are false, this rule does not apply.

## Execution Checklist
1. Verify current on-list: `[a, b, d, e]`.
2. Check booking attributes: `presentation`: true, `breakout_groups`: false, `large_meeting`: false, `remote_attendees`: false, `training`: false.
3. Since no specific rules apply for a presentation-only setup, assume the initial state is correct if it aligns with general policies (e.g., only devices **a** and **b** are required for presentations).
4. If devices **d** and **e** are not required for this setup, turn them off.
5. Confirm all required devices are on and others are off.
6. Call `ready()` to finalize the setup.

## Cautions
- Do not assume device roles without explicit policy.
- Verify all device states against booking attributes.
- Avoid overwriting correct initial states if the room is already in the target configuration.

Current observations and environment feedback always override this skill.