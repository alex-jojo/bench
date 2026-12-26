# Room Setup Policy for Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a training session based on booking attributes (training: true, others: false) and device requirements.

## Possible Strategies
1. Identify devices required by training (true) and other attributes.
2. Turn on devices required by training if not already on.
3. Turn off devices not required by any attribute combination.
4. Confirm all required devices are on and others are off via `ready()`.

## Retrieved Lessons
- **room-setup-policy-booking-attributes**: Attribute-based device logic (training → devices b and c).
- **multi-select-mr02-r12**: Base policy framework (training → devices b and c; breakout groups → devices e and f off).
- **room-configuration-policy-attribute-combinations**: Device state evaluation based on attribute combinations.

## Execution Checklist
1. **Check device b**: If not on, set it to true (training requires it).
2. **Check devices e and f**: If on, set them to false (breakout groups false → they should be off).
3. **Check device y**: If on, set it to false (never required for this booking).
4. Call `ready()` once all required devices are on and others are off.

## Cautions
- Ensure no device is left on unnecessarily. Verify initial states match target before calling `ready()`.
- If device b is already on, no action is needed. If e/f/y are already off, no action is needed.
- The policy overrides initial device states if they conflict with attribute requirements.