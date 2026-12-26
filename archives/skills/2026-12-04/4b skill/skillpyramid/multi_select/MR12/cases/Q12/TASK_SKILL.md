# Setup Meeting Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees, ensuring required devices are on and others are off.

## Possible Strategies
1. Evaluate booking attributes to determine required devices.
2. Compare current on-list with required devices.
3. Adjust devices as needed and call `ready()` when complete.

## Retrieved Lessons
- **Remote attendees (true)** require device `b` to be on (from multi-select-mr12-r08).
- **Large meeting (false)** and **training (false)** mean devices like `a` and `d` are not required.
- **Device `d`** was initially on but turned off in previous setups when not required (from multi-select-mr12-r08).

## Execution Checklist
1. **Check device `a`**: If on, turn it off (not required for remote attendees).
2. **Check device `d`**: If on, turn it off (not required for remote attendees).
3. **Confirm only device `b` is on**: Ensure no other devices are unnecessarily on.
4. **Call `ready()`**: Once all required devices are on and others are off.

## Cautions
- Do not leave devices on unless explicitly required by attributes.
- Verify initial states match policy requirements before adjustments.
- If all switches start correct, call `ready()` immediately.

Current observations and environment feedback always override this skill.