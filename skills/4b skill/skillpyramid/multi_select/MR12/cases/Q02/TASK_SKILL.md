# Setup Meeting Room for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a presentation based on booking attributes. Ensure required devices are on, unnecessary devices are off, and confirm readiness.

## Possible Strategies
1. Identify devices required for presentation (true) and other attributes.
2. Turn on devices associated with presentation.
3. Turn off devices not required by any attribute.
4. Confirm readiness with `ready()`.

## Retrieved Lessons
- **multi-select-mr12-r07**: Devices `b`, `d`, and `e` are required for presentation when training is false.
- **multi-select-mr12-r09**: Presentation requires devices `a`, `b`, and `e` to be on. `d` and `x` are turned off when not required.
- **multi-select-mr12-r08**: Training (false) and large_meeting (false) mean only presentation-related devices (`a`, `b`, `e`) are required.

## Execution Checklist
- **Check device states**: 
  - `a` and `b` are already on (required for presentation).
  - `d` and `e` are on but not required (turn them off).
- **Turn off unnecessary devices**: 
  - Use `set_device(d, false)` and `set_device(e, false)`.
- **Confirm readiness**: 
  - Call `ready()` after ensuring all required devices are on and others are off.

## Cautions
- Only turn off devices not required by any attribute (e.g., `d`, `e`).
- Do not alter devices tied to other attributes (e.g., `a`, `b` are required).
- Verify device mappings from the catalog to avoid errors.
- If all switches start correct, call `ready()` immediately.