# Room Setup for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large meetings, applying attribute-specific rules from historical patterns.

## Possible Strategies
1. Evaluate booking attributes to determine device requirements.
2. Apply rules from retrieved skills for large_meeting and other attributes.
3. Adjust devices to target state, prioritizing attribute-specific requirements.

## Retrieved Lessons
- **multi-select-mr08-r05** indicates device `c` must be off when `presentation` is false.
- **multi-select-mr08-r13** shows device `y` is explicitly turned off in breakout group scenarios, suggesting it should be off for large meetings too.
- **multi-select-mr08-r05** also implies device `f` is only required when `breakout_groups` is true (not applicable here).

## Execution Checklist
1. Confirm `presentation: false` in booking attributes.
   - If true, device `c` must be off.
   - If false, device `c` is initially on and must be turned off.
2. Confirm `large_meeting: true` in booking attributes.
   - No direct device rules for `large_meeting` alone, but device `e` is initially on and may be required.
3. Confirm `breakout_groups: false` in booking attributes.
   - Device `f` is not required when `breakout_groups` is false and must be turned off.
4. Confirm `y` is off (no rule explicitly requires it for large meetings).
5. Call `ready()` only when all required devices are on and others are off.

## Cautions
- No explicit policy rules for `large_meeting` alone; decisions rely on historical patterns.
- Device `f` is only required when `breakout_groups` is true (not applicable here).
- Device `c` must be off when `presentation` is false (current booking has `presentation: false`).
- Device `y` is not required for large meetings and should be off.

Current observations and environment feedback always override this skill.