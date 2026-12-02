# Setup Training Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a training session based on booking attributes and initial device states.

## Possible Strategies
1. Identify required devices for training (a, b, d) based on booking attributes.
2. Turn off devices not needed for training (f, y).
3. Confirm room readiness by calling `ready()`.

## Retrieved Lessons
- **Training (true)** requires devices **a** and **b** (from multi-select-mr08-r08).
- **Training (true)** and **breakout_groups (false)** require devices **a, c, d, e** to be on (from multi-select-mr08-r14).
- **Device y** must be off when breakout_groups is false (from multi-select-mr08-r14).
- **Device f** is explicitly off in this configuration (from multi-select-mr08-r14).

## Execution Checklist
1. Check if **a** is on. If off, call `set_device("a", true)`.
2. Check if **b** is on. If off, call `set_device("b", true)`.
3. Check if **d** is on. If off, call `set_device("d", true)`.
4. Check if **f** is on. If on, call `set_device("f", false)`.
5. Check if **y** is on. If on, call `set_device("y", false)`.
6. Call `ready()` once all devices are in the correct state.

## Cautions
- Ensure device catalog aligns with retrieved skills.
- Verify device states before adjusting.
- If all switches start correct, the room can succeed with zero process points.
- The final on-list must match the target state for task_success.