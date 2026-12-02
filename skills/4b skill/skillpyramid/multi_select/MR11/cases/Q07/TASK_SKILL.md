# Device Setup for Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session based on booking attributes, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices required for training (training = true).
2. Check initial device states against policy rules.
3. Adjust devices to match policy requirements.
4. Confirm room is ready by calling `ready()`.

## Retrieved Lessons
- **device-setup-booking-attributes**: Maps attributes to device states (e.g., training → devices c, e on).
- **multi-select-mr11-r12**: Training requires devices a, b, c when presentation is true. Since presentation is false here, only devices related to training are considered.

## Execution Checklist
1. Check initial device states: c, e, f, y are on.
2. Determine required devices based on attributes:
   - **Training (true)**: Devices c and e are required and already on.
   - **Breakout_groups (false)** and **large_meeting (false)**: Devices f and y are not required.
3. Turn off devices f and y:
   - `set_device("f", false)`
   - `set_device("y", false)`
4. Confirm all required devices are on and others are off.
5. Call `ready()` once.

## Cautions
- Initial device states may already match the target. Avoid redundant toggles.
- Breakout_groups and large_meeting being false implies no additional device needs.
- If all switches start correct, the room can succeed with zero process points.
- Always verify final device states match the policy after adjustments.