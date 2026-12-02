# Meeting Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration for meetings with remote attendees, ensuring devices align with the venue's setup policy.

## Possible Strategies
1. Identify devices required when `remote_attendees: true` based on historical patterns.
2. Adjust devices iteratively, verifying state after each change.
3. Confirm readiness only when all required devices are on and others are off.

## Retrieved Lessons
- **multi-select-mr01-r20**: When breakout_groups is true, devices `a`, `c`, `e` are on, and `x`, `y` are off. Though breakout_groups is false here, this suggests `x`/`y` may be excluded for remote setups.
- **multi-select-mr01-r15**: When `remote_attendees: true`, devices `a`, `b`, `e` are activated, implying they are likely required.
- **multi-select-mr01-r19**: When `presentation` and `large_meeting` are true, `d` and `x` are off. Though these attributes are false here, it suggests `x` may be excluded for remote setups.

## Execution Checklist
1. **Verify current device states**:
   - `a`: on (already correct)
   - `b`: on (already correct)
   - `d`: on (possibly required; no explicit rule to change)
   - `x`: on (likely needs to be off for remote setups)
   - `y`: on (likely needs to be off for remote setups)
   - `e`: off (needs to be turned on based on r15)

2. **Adjust devices**:
   - Call `set_device("e", true)` to ensure `e` is on.
   - Call `set_device("x", false)` to turn off `x`.
   - Call `set_device("y", false)` to turn off `y`.

3. **Confirm readiness**:
   - After all adjustments, call `ready()` to finalize the setup.

## Cautions
- **Ambiguity in device rules**: No explicit policy defines device states for `remote_attendees: true` alone. Decisions are based on indirect evidence from other scenarios.
- **Potential over-adjustment**: Turning off `d` may be unnecessary if it's required for other attributes not active here.
- **Limited historical data**: Single-episode patterns may not reflect universal rules (e.g., `e` might be required for other attributes too).

Current observations and environment feedback always override this skill.