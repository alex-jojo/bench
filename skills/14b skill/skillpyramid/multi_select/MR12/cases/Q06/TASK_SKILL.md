# Meeting Room Breakout Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional device configuration for breakout groups and remote attendees based on booking attributes

## Possible Strategies
1. Apply breakout_groups rules to disable non-essential devices (x, f, y)
2. Apply remote_attendees rules to enable connectivity devices (b, d)
3. Verify all other devices are powered off
4. Confirm readiness with `ready()` when target state is achieved

## Retrieved Lessons
- From `multi-select-mr12-r20`: When breakout_groups is true, devices f, x, y must be off. When remote_attendees is true, devices b and d must be on.
- From `multi-select-mr12-r01`: Breakout groups require specific device toggles (d and x off, f on), but this conflicts with other rules when remote_attendees is true.
- From `multi-select-mr12-r15`: Confirmed that turning off d, f, x during breakout_groups leads to failure, indicating these devices might need to be on in some contexts.

## Execution Checklist
1. **Assess current state**:
   - Initial on-list: `a`, `x`
   - Booking attributes: `breakout_groups = true`, `remote_attendees = true`

2. **Apply breakout_groups rules**:
   - Turn off `x` (currently on)
   - Turn off `f` (if on, not in initial state)
   - Turn off `y` (if on, not in initial state)

3. **Apply remote_attendees rules**:
   - Turn on `b` (currently off)
   - Turn on `d` (currently off)

4. **Check other devices**:
   - Turn off `a` (not required for this configuration)
   - Ensure `c` remains off (no requirement in this scenario)

5. **Verify final state**:
   - Required devices: `b`, `d` must be on
   - All other devices: `a`, `x`, `f`, `y`, `c` must be off

6. **Call `ready()`** when all target states are achieved

## Cautions
- Conflicting rules exist between different provisional skills (e.g., `r01` vs `r15`). Prioritize rules from `multi-select-mr12-r20` for this specific attribute combination.
- Ensure `ready()` is only called after all required devices are on and others are off.
- Device `a` is not required for this configuration but was initially on - must be turned off.
- Device `c` status is unconfirmed for this scenario; assume off unless required by other attributes.

Current observations and environment feedback always override this skill.