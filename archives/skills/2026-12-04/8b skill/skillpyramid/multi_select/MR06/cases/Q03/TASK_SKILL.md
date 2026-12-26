# Meeting Room Setup with Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on breakout_groups and presentation attributes, ensuring proper states for meetings with breakout sessions and presentations.

## Possible Strategies
1. **Identify Required Devices**:
   - **Breakout Groups (true)**: Turn on devices `b`, `e`, and `f` (per device-setup-for-training-and-breakout-groups).
   - **Presentation (true)**: Ensure device `a` is on (already on) and turn on device `c` (initially off).
   - **General Off States**: Turn off device `y` (already off) and ensure no other devices are left in incorrect states.

2. **Adjust Current State**:
   - Compare the current on-list (`a`, `b`, `d`, `e`) with the target state derived from booking attributes.
   - Activate required devices and deactivate others as needed.

3. **Confirm Readiness**:
   - Call `ready()` once all required devices are on and others are off.

## Retrieved Lessons
- **device-setup-for-training-and-breakout-groups**: Breakout groups require `b`, `e`, and `f` to be on. Presentation may require `a` and `c` to be on.
- **multi-select-mr06-r12**: Presentation (true) confirms `a` and `c` should be on.
- **multi-select-mr06-r03**: Large meetings (false) do not affect `d`'s state, so it remains on.

## Execution Checklist
- **Check Current State**: Devices `a`, `b`, `d`, `e` are on. `c` and `f` are off. `y` is off.
- **Set Device `c` to On**: Required for presentation (true).
- **Set Device `f` to On**: Required for breakout groups (true).
- **Verify Final State**: Ensure `a`, `b`, `c`, `d`, `e`, `f` are on. `y` is off.
- **Call `ready()`**: Confirm all required devices are on and others are off.

## Cautions
- **Device `d`**: Remains on as no conflicting rules apply (large_meeting is false).
- **Device `y`**: Already off; no action needed.
- **Unresolved Dependencies**: Ensure no other attributes (e.g., `training`, `remote_attendees`) inadvertently affect device states.
- **Policy Compliance**: Follow the fixed setup policy strictly to avoid incorrect device states.

Current observations and environment feedback always override this skill.