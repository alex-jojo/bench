# Room Setup for Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room devices according to the booking attributes: breakout_groups, presentation, and remote_attendees. Ensure required devices are on and others are off.

## Possible Strategies
1. Identify devices required by the booking attributes (up to two attributes per device).
2. Adjust device states based on the policy.
3. Confirm readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **Breakout_groups (true)** requires devices like `e` and `f` to be on.
- **Presentation (true) and remote_attendees (true)** require devices `a`, `b`, `c`, and `d` to be on.
- **Large_meeting (false)** and **training (false)** do not trigger additional device requirements.
- **Breakout_groups (true)** may require specific devices to be off (e.g., `d`).

## Execution Checklist
1. **Check device `e`:** If not on, turn it on using `set_device("e", true)`.
2. **Check device `d`:** If on, turn it off using `set_device("d", false)`.
3. **Verify final state:** Ensure devices `a`, `b`, `c`, `e`, `f` are on and all others are off.
4. **Call ready():** Once all required devices are on and others are off, invoke `ready()`.

## Cautions
- Only two attributes may influence a device’s state at a time.
- Initial device states may differ from target, but final states must match policy.
- Current observations and environment feedback always override this skill.