# Room Setup for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with breakout groups and remote attendees, ensuring devices are on/off according to a fixed policy tied to at most two attributes.

## Possible Strategies
1. Identify devices required by breakout_groups and remote_attendees attributes.
2. Turn on devices required by these attributes if not already on.
3. Turn off devices not required by any attribute.
4. Confirm readiness via `ready()`.

## Retrieved Lessons
- **Breakout_groups (true)**: Devices `e` and `f` must be off.
- **Remote_attendees (true)**: Devices `a` must be on.
- **Policy**: Devices are on if required by at most two attributes; off otherwise.

## Execution Checklist
- **Check current on-list**: Devices `a` and `x` are on.
- **Turn off `x`**: Not required by any attribute (breakout_groups and remote_attendees do not specify `x`).
- **Ensure `e` and `f` are off**: Already off per policy.
- **Call `ready()`**: All required devices are on (`a`), others off (`x`, `e`, `f`).

## Cautions
- Only adjust devices explicitly required by attributes.
- Avoid exceeding 12 tool calls.
- If `x` is initially on, it must be turned off to comply with policy.