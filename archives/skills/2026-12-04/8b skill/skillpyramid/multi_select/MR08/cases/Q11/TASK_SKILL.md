# Room Setup Policy Enforcement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room according to booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) and device states, ensuring all required devices are on and others are off.

## Possible Strategies
1. **Identify Required Devices**: Apply rules from retrieved skills to determine which devices must be on/off based on the booking attributes.
2. **Check Initial State**: Compare current device states (x, y are on) with target states from policy rules.
3. **Sequentially Adjust Devices**: Turn devices on/off one at a time, confirming each change.
4. **Final Confirmation**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Training, Large Meeting, Breakout Groups (R04)**: Devices `a`, `b`, `d` must be on; `y` must be off.
- **Training, Remote Attendees (R20)**: Devices `a`, `c`, `e` must be on; `x`, `y` must be off.
- **Presentation, Remote Attendees (R16)**: Devices `a`, `b`, `c`, `d` must be on; `f`, `x` must be off.
- **Training, Breakout Groups (R13)**: Devices `b`, `c`, `e`, `f` must be on; `y` must be off.
- **Large Meeting, Breakout Groups (R02)**: Devices `c`, `e`, `f` must be on; `a`, `d`, `x` must be off.

## Execution Checklist
1. **Turn off `x`**: Required by `remote_attendees` (R20, R16) and `large_meeting` (R02).  
   - If `x` is on, call `set_device("x", false)`.
2. **Turn off `y`**: Required by `breakout_groups` (R04, R13).  
   - If `y` is on, call `set_device("y", false)`.
3. **Turn on `a`**: Required by `training` (R04, R20), `presentation` (R16), and `large_meeting` (R02).  
   - If `a` is off, call `set_device("a", true)`.
4. **Turn on `b`**: Required by `training` (R04, R13), `presentation` (R16).  
   - If `b` is off, call `set_device("b", true)`.
5. **Turn on `c`**: Required by `training` (R20), `presentation` (R16), `large_meeting` (R02).  
   - If `c` is off, call `set_device("c", true)`.
6. **Turn on `d`**: Required by `training` (R04), `presentation` (R16), `large_meeting` (R02).  
   - If `d` is off, call `set_device("d", true)`.
7. **Turn on `e`**: Required by `training` (R13), `large_meeting` (R02).  
   - If `e` is off, call `set_device("e", true)`.
8. **Turn on `f`**: Required by `training` (R13), `large_meeting` (R02).  
   - If `f` is off, call `set_device("f", true)`.
9. **Call `ready()`**: Confirm all required devices are on (`a`, `b`, `c`, `d`, `e`, `f`) and others are off (`x`, `y`).  
   - Ensure `calls_left` > 0 before calling `ready()`.

## Cautions
- **Conflicting Rules**: Some devices (e.g., `f`) may have conflicting requirements from different skills. Prioritize rules based on attribute overlap (e.g., `large_meeting` and `breakout_groups`).
- **Initial State**: Devices `x` and `y` are already on, so they must be explicitly turned off.
- **Unresolved Ambiguity**: Rules for `b` and `d` may depend on untested attributes (e.g., `presentation`). Verify states if task fails.
- **Device Overlap**: Ensure no device is toggled unnecessarily (e.g., `a`, `b`, `d` may already be on).

Current observations and environment feedback always override this skill.