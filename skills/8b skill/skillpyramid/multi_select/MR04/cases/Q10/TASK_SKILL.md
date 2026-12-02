# Room Setup for Presentation, Breakout Groups, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with presentation requirements, breakout groups, and remote attendees by applying attribute-based device state rules.

## Possible Strategies
1. Apply attribute-based rules for `presentation`, `breakout_groups`, and `remote_attendees` to determine required device states.
2. Compare current device states with target states derived from policy rules.
3. Sequentially adjust devices that need state changes while preserving initial correct states.
4. Confirm final configuration with `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Attribute-based rules**: Use `presentation`, `breakout_groups`, and `remote_attendees` to determine device states (from `room-setup-training-breakout-groups`, `multi-select-mr04-r16`).
- **Fixed device states**: Devices `a` and `d` are always on for breakout groups (from `room-setup-training-breakout-groups`).
- **Presentation/remote rules**: Turn on `a`, `b`, `c` and turn off `f` when `presentation` and `remote_attendees` are true (from `multi-select-mr04-r16`).
- **Exclude untested devices**: Avoid modifying devices not covered by attribute rules (e.g., `e`, `x`, `y`).

## Execution Checklist
1. **Verify initial states**:
   - Devices `a`, `b`, `c`, `d`, `f` are on (observed).
   - Device `e` is off (not in initial on-list).
2. **Apply rules**:
   - **`presentation` and `remote_attendees` are true**:
     - Ensure `a`, `b`, `c` are on (already on).
     - Turn off `f` (currently on) per `multi-select-mr04-r16` evidence.
   - **`breakout_groups` is true**:
     - Confirm `a` and `d` remain on (already on).
3. **Adjust devices**:
   - Call `set_device("f", false)` to turn off `f`.
4. **Final confirmation**:
   - Call `ready()` when all required devices are on (`a`, `b`, `c`, `d`) and others are off (`f`).

## Cautions
- **Unresolved dependencies**: Device `c`'s state depends on untested rules (e.g., `breakout_groups` or `presentation`).
- **Policy conflicts**: If `large_meeting` or `training` attributes change, additional rules may apply.
- **Manual override**: If device `f`'s state is critical, verify against trajectory R16's success criteria before modification.

Current observations and environment feedback always override this skill.