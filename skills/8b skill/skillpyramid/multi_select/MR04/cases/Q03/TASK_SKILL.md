# Room Setup for Presentation with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and presentations using attribute-based device control, ensuring required devices are on and others are off.

## Possible Strategies
1. **Identify Required Devices**: Use attribute-based rules to determine which devices should be on for breakout groups and presentations.
2. **Adjust Initial State**: Turn off device `e` if it was initially on (observed in trajectories as an incorrect state).
3. **Activate Additional Devices**: Turn on device `f` if breakout groups require it (based on attribute-based rules).
4. **Confirm Completion**: Call `ready()` when all required devices match the target state.

## Retrieved Lessons
- **Device State Rules**: 
  - `presentation: true` → device `a` must be on (already on).
  - `breakout_groups: true` → device `f` should be on (initially off, needs activation).
  - Device `e` must be off if initially on (observed in trajectories as incorrect).
- **Fixed States**: 
  - Devices `a` and `d` are always on (initially on and not modified).
  - Device `b` remains on as it was initially on and no rule indicates it should be off.

## Execution Checklist
- **Check Device `e`**: If on, call `set_device("e", false)`.
- **Check Device `f`**: If off, call `set_device("f", true)`.
- **Verify Final State**: Ensure devices `a`, `b`, `d`, and `f` are on; all others are off.
- **Confirm Completion**: Call `ready()` when all adjustments are made and the final state matches the target.

## Cautions
- **Unverified Rules**: Device `f`'s requirement for breakout groups is inferred from similar scenarios; no explicit rule exists in the current context.
- **Initial State Dependency**: Adjustments depend on the initial on-list (`a`, `b`, `d`, `e`). If the initial state changes, this skill may require modification.
- **Attribute Interactions**: The policy allows up to two attributes per device, but interactions between `presentation` and `breakout_groups` are not explicitly defined in the retrieved skills.

Current observations and environment feedback always override this skill.