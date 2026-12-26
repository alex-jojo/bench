# Setup Meeting Room by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to ensure required devices are on and others are off.

## Possible Strategies
1. **Evaluate Attributes**: Identify true attributes (presentation: true, others: false).
2. **Apply Rules**: 
   - **Presentation (true)**: Turn on `x` and `b`.
   - **Breakout Groups (false)**: Turn off `f` and `y`.
   - **Remote Attendees (false)**: Turn off `f` and `x`.
   - **Training (false)**: Turn off `f` and `x`.
   - **Large Meeting (false)**: Turn off `d` and `y`.
3. **Adjust Devices**: Set switches for devices in incorrect states.
4. **Confirm Readiness**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Use attribute-based device state evaluation. Prioritize on-rules for true attributes and off-rules for false attributes. Resolve conflicts by applying on-rules first.

## Execution Checklist
- **Check Initial State**: Current devices on: `a`, `b`, `d`, `e`.
- **Turn On**: 
  - `x` (required for presentation).
- **Turn Off**: 
  - `a`, `d`, `e` (non-required devices).
  - `f`, `y` (off due to false attributes).
- **Verify**: Ensure `x` and `b` are on; all others are off.
- **Call ready()**: When all adjustments are complete.

## Cautions
- Conflicts between on/off rules for overlapping attributes (e.g., presentation and remote_attendees) should prioritize on-rules for true attributes.
- Ensure no conflicting attribute combinations are present.
- The initial state may require multiple adjustments for non-required devices.
Current observations and environment feedback always override this skill.