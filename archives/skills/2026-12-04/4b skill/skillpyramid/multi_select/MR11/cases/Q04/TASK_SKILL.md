# Device Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes (breakout_groups, presentation, remote_attendees) to ensure devices are on/off according to policy rules.

## Possible Strategies
1. Identify devices required by booking attributes (breakout_groups, presentation, remote_attendees).
2. Adjust devices to match policy requirements (up to two attributes per device).
3. Turn off devices not required by any attribute.
4. Confirm room readiness via `ready()`.

## Retrieved Lessons
- **Breakout groups (true):** Devices `a`, `b`, and `f` must be on; `d` and `x` must be off (from multi-select-mr11-r15).
- **Presentation (true):** Devices `a` and `b` are required (from multi-select-mr11-r12).
- **Remote attendees (true):** Device `b` is required for remote participation (from multi-select-mr11-r15).

## Execution Checklist
1. Check if `f` is on. If off, turn it on.
2. Check if `d` is on. If on, turn it off.
3. Check if `e` is on. If on, turn it off.
4. Call `ready()` when all required devices are on and others are off.

## Cautions
- Only adjust devices required by the booking attributes.
- Verify that no device is left on unnecessarily.
- Confirm initial state matches target before calling `ready()`.
- If `f` is already on, no action is needed.
- If `d` or `e` are already off, no action is needed.

Current observations and environment feedback always override this skill.