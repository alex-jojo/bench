# Room Setup Policy for Breakout, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for breakout groups, presentations, and remote attendees by aligning device states with booking attributes.

## Possible Strategies
1. **Attribute Mapping**: Identify devices required by breakout groups, presentation, and remote attendees.
2. **Device Activation**: Turn on devices linked to these attributes.
3. **State Verification**: Ensure all required devices are on and others are off.
4. **Final Confirmation**: Call `ready()` once the room meets the target state.

## Retrieved Lessons
- **Breakout Groups (true)**: Devices `d`, `e`, and `f` must be on (as per multi-select-mr01-r05 and room-setup-policy-based-on-booking-attributes).
- **Presentation (true)**: Device `a` must be on (as per multi-select-mr01-r05).
- **Remote Attendees (true)**: Devices `a`, `b`, `c`, `d`, `e`, and `f` should be on (as per multi-select-mr01-r17).
- **Policy Constraints**: Each device is required by at most two attributes (as per room-setup-policy-based-on-booking-attributes).

## Execution Checklist
1. **Check Device `e`**: 
   - If `e` is off, call `set_device("e", true)`.
   - If `e` is on, proceed to verification.
2. **Verify Device States**:
   - Ensure all required devices (`a`, `b`, `c`, `d`, `e`, `f`) are on.
   - Confirm no other devices are on (e.g., `y` is off).
3. **Call `ready()`**:
   - Once all required devices are on and others are off, call `ready()`.

## Cautions
- **Device `c`**: May be required by remote attendees but not explicitly tied to attributes. Leave it on if initially active.
- **Device `y`**: Not required by any attributes; ensure it is off.
- **Attribute Overlap**: Avoid devices governed by more than two attributes (e.g., `a` may be tied to presentation and remote attendees).
- **Policy Compliance**: Only adjust devices explicitly linked to booking attributes; do not modify others without evidence.

Current observations and environment feedback always override this skill.