# Room Setup for Large Meeting with Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Meeting-room configuration for large meetings with training sessions, ensuring correct device states based on booking attributes.

## Possible Strategies
1. Evaluate device requirements based on training and large_meeting attributes
2. Adjust device states according to policy rules (turn off f/y, ensure a/c on)
3. Verify all non-required devices are powered off
4. Confirm setup with ready() call

## Retrieved Lessons
- From multi-select-mr02-r12: When training is true and breakout_groups is false, devices f and y should be turned off, and devices a and c should be on.
- From multi-select-mr02-r10: Breakout group device control logic for large meetings (though not applicable here since breakout_groups is false).
- From multi-select-mr02-r16: Large meeting device state validation techniques when breakout_groups is false.

## Execution Checklist
1. Check current device states from initial observation: devices c, e, f, y are on
2. Turn off devices f and y (since training is true and breakout_groups is false)
3. Ensure device a is on (not present in initial on-list)
4. Verify device c remains on (already on in initial state)
5. Confirm all other devices (d, x, etc.) are off
6. Call ready() when all required devices are on and others are off

## Cautions
- Do not assume breakout_groups is active (current booking has breakout_groups: false)
- Verify device catalog IDs match current observation (a, c, d, e, f, x, y)
- Respect the 12-call limit including ready() submission
- If any device state change fails (ok: false), re-attempt after verifying the current state

Current observations and environment feedback always override this skill.