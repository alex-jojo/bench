# Setup Meeting Room for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a breakout group session with a presentation, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices required by breakout_groups and presentation attributes.
2. Verify initial on-list against policy requirements.
3. Call ready() if all required devices are on and others are off.

## Retrieved Lessons
- **Breakout groups (true)** require devices a, b, and f to be on (from multi-select-mr08-r08).
- **Presentation (true)** requires devices d and e to be on (from multi-select-mr08-r06).
- Initial on-list includes a, b, d, e, but f is missing (from initial observation).

## Execution Checklist
1. Check if device **f** is on:
   - If **f** is off, call `set_device("f", true)`.
2. Confirm all required devices (a, b, d, e, f) are on and no others are on.
3. Call `ready()` to finalize the setup.

## Cautions
- Assume initial on-list matches policy unless contradicted by environment feedback.
- If device **f** is already on, no action is needed.
- Ensure no additional devices are left on beyond those required by the booking attributes.