# Training Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to the training session setup policy, ensuring only required devices are on and others are off.

## Possible Strategies
1. Identify devices required when training is true (from historical rules)
2. Turn off all non-required devices
3. Verify configuration matches policy and call ready()

## Retrieved Lessons
- From multi-select-mr12-r20: Device `c` must be on when training is true
- From multi-select-mr12-r04: When breakout_groups is false, devices `e` and `y` may be off
- From multi-select-mr12-r12: When training is true, device `c` is required regardless of other attributes

## Execution Checklist
1. Confirm current booking attributes: training=true, breakout_groups=false, remote_attendees=false
2. Check initial on-list: c, e, f, y
3. Apply policy:
   - Keep device `c` on (already on)
   - Turn off devices `e`, `f`, and `y` (not required for training-only setup)
4. Execute changes one at a time using set_device(device, false)
5. After all required devices are on and others are off, call ready()

## Cautions
- Only training attribute is active; no other attributes (breakout_groups, remote_attendees) require additional devices
- Verify each device change individually to avoid exceeding call limits
- If initial state already matches target, call ready() immediately
- Do not assume devices like `a` or `b` are required unless explicitly stated in rules

Current observations and environment feedback always override this skill.