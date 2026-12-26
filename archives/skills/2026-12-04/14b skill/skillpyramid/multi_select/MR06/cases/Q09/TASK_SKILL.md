# Configure Room for Large Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration for large meetings with training sessions, applying policy rules based on booking attributes

## Possible Strategies
1. Analyze current booking attributes (large_meeting: true, training: true, breakout_groups: false)
2. Apply device configuration rules from retrieved skills for large meetings and training sessions
3. Adjust devices to match required states (turn on b, turn off f and y)
4. Confirm setup with ready() when all devices are in target state

## Retrieved Lessons
- From multi-select-mr06-r12: When breakout_groups is false, turn on b and e, turn off f and y
- From multi-select-mr06-r19: Training sessions require a, b, e on and y off (but breakout_groups is false here)
- From multi-select-mr06-r20: Large meetings require x and y off (but y is already on in initial state)

## Execution Checklist
1. Check current device state: c, e, f, y are on
2. Set device b to on (if not already on)
3. Set device f to off (if not already off)
4. Set device y to off (if not already off)
5. Verify final state: b, c, e on; f, y off
6. Call ready() when all required devices are on and others are off

## Cautions
- Breakout_groups is false but some skills reference it, requiring careful attribute filtering
- Device state adjustments must follow the one-switch-at-a-time protocol
- Must verify final state matches policy for large_meeting and training attributes
- If initial state already matches target, call ready() immediately

Current observations and environment feedback always override this skill.