# Room Setup for Presentation Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes, ensuring devices are on/off according to the policy and ready() is called once.

## Possible Strategies
1. **Attribute Analysis**: Identify devices tied to "presentation" (true) and others (false).
2. **Device Rules**: Only turn on devices required by "presentation" (e.g., projector). Turn off others not tied to attributes.
3. **Final Verification**: Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **room-setup-policy-based-on-booking-attributes**: Maps attributes to devices (e.g., "presentation" → device `a`).
- **multi-select-mr01-r05**: Confirms "presentation" requires device `a` to be on, while others are off if not tied to attributes.

## Execution Checklist
- **Check device `a`**: Must be on (required by "presentation").
- **Check devices `b`, `d`, `e`**: Must be off (not required by any attributes).
- **Call `ready()`**: Only once, after all adjustments.

## Cautions
- Assume initial device states may already match policy. Avoid unnecessary toggles.
- If all switches start correct, call `ready()` immediately.
- Use `set_device` to adjust devices as needed, then verify final state.