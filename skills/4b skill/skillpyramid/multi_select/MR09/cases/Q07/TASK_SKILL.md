# Setup Training Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session based on booking attributes and initial device states, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices required for training (a, b) based on attributes.
2. Check current device states and adjust as needed.
3. Turn off devices not required for training (c, e, f, y).
4. Call ready() when all adjustments are complete.

## Retrieved Lessons
- **Training (true)** requires devices **a** and **b** to be on (multi-select-mr09-r15).
- **Breakout groups (false)** and **large meeting (false)** do not require additional devices (multi-select-mr09-r15).
- Devices not in the initial on-list (a, b) should be turned on if required (multi-select-mr09-r15).

## Execution Checklist
1. Check if device **a** is on. If off, call `set_device(a, true)`.
2. Check if device **b** is on. If off, call `set_device(b, true)`.
3. Check if device **c** is on. If on, call `set_device(c, false)`.
4. Check if device **e** is on. If on, call `set_device(e, false)`.
5. Check if device **f** is on. If on, call `set_device(f, false)`.
6. Check if device **y** is on. If on, call `set_device(y, false)`.

## Cautions
- Device catalog is not provided; assume initial on-list matches target if no adjustments are needed.
- If all switches start correct, the room can succeed with zero process points.
- Current observations and environment feedback always override this skill.