# Room Setup Policy Enforcer

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting rooms based on attendee profiles and device policies when setup rules depend on meeting attributes. Ensures required devices are on, others are off, and confirms readiness.

## Possible Strategies
1. **Identify relevant policy rules** for `remote_attendees` and `breakout_groups` using retrieved skills.
2. **Determine target device states** based on attribute combinations.
3. **Compare with current device states** from the observation.
4. **Adjust devices** to match the target configuration.
5. **Call ready()** when all required devices are on and others are off.

## Retrieved Lessons
- **Breakout Groups (true)**: Device `a` must be on (already on), `d` and `x` must be off (x is on, needs adjustment).
- **Remote Attendees (true)**: No direct device rules in retrieved skills, but inferred from context.
- **Large Meeting (false)**: No impact on device states in this scenario.

## Execution Checklist
1. **Check `breakout_groups` and `remote_attendees` attributes**:
   - `breakout_groups` is true → apply rules from `multi-select-mr02-r01`.
   - `remote_attendees` is true → no explicit rules, but infer from context.
2. **Verify current device states**:
   - Devices `a` and `x` are on (from initial observation).
   - Device `d` is off (not in initial on-list).
3. **Adjust devices to target states**:
   - Turn off device `x` (required by `breakout_groups` true).
   - Ensure no other devices are on (e.g., `d` is already off).
4. **Call `ready()`** when all required devices are on and others are off.

## Cautions
- Assumes policy rules from retrieved skills are consistent across scenarios.
- No commands available for device manipulation (use `set_device` as per action space).
- If `task_success` fails, verify if additional devices (e.g., `d`, `e`, `f`) need adjustment based on untested rules.
- Current observations and environment feedback always override this skill.