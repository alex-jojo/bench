# Device Setup for Large Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (training and large_meeting) to ensure required devices are on and others are off.

## Possible Strategies
1. Identify devices required by training and large_meeting attributes.
2. Turn on required devices (a, b, c, f) and turn off unnecessary devices (e, y).
3. Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **device-setup-booking-attributes**: Map attributes to device requirements (training and large_meeting).
- **multi-select-mr11-r04**: Training and large_meeting require devices a, b, f to be on; e and y should be off.
- **multi-select-mr11-r12**: Training requires devices a, b, c to be on when presentation is true (though presentation is false here, training alone still requires these).

## Execution Checklist
1. Check if device `a` is off → turn on.
2. Check if device `b` is off → turn on.
3. Check if device `e` is on → turn off.
4. Check if device `y` is on → turn off.
5. Call `ready()` once all required devices are on and others are off.

## Cautions
- Ensure device IDs match the catalog (a, b, c, f, e, y).
- Verify that turning off e and y does not violate any policy.
- Confirm that the final on-list matches the target configuration derived from booking attributes.