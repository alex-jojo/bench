# Device Configuration for Meeting Rooms with Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room based on booking attributes (presentation, remote attendees, breakout groups, etc.) and ensure all required devices are on while others are off.

## Possible Strategies
1. **Identify Required Devices**: 
   - When `presentation` and `remote_attendees` are true, ensure devices `a`, `b`, `c`, `d` are on (per multi-select-mr08-r16).
   - Turn off device `f` if it is on (as per multi-select-mr08-r16).
2. **Check Breakout Groups**: 
   - If `breakout_groups` is true, ensure no conflicting devices are on (per multi-select-mr08-r02).
3. **Validate States**: 
   - Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **Presentation + Remote Attendees**: Devices `a`, `b`, `c`, `d` must be on; `f` and `x` must be off (multi-select-mr08-r16).
- **Breakout Groups**: Ensure no devices are left on that conflict with group splits (multi-select-mr08-r02).
- **Device State Validation**: Always verify initial states against policy rules (multi-select-mr08-r13).

## Execution Checklist
1. **Check Initial State**: 
   - Devices `a`, `b`, `c`, `d`, `f` are on (initial observation).
2. **Adjust Devices**: 
   - Call `set_device("f", false)` to turn off `f` (required by presentation + remote attendees).
3. **Confirm Readiness**: 
   - Ensure no other devices (e.g., `x`) are on that should be off.
   - Call `ready()` when all required devices are on and others are off.

## Cautions
- **Assume Policy Consistency**: Rules from historical episodes (e.g., multi-select-mr08-r16) apply unless overridden by new attributes.
- **Avoid Unnecessary Changes**: Do not toggle devices already in the correct state.
- **Prioritize Conflicting Rules**: If multiple rules apply, follow the most specific combination (e.g., `presentation` + `remote_attendees` > `breakout_groups` alone).

Current observations and environment feedback always override this skill.