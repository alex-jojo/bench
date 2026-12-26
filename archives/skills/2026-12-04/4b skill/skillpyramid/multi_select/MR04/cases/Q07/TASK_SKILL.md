# Meeting Room Setup for Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session by setting devices according to booking attributes and policy rules.

## Possible Strategies
1. Identify required devices based on the "training" attribute being true.
2. Turn on devices a, b, d (as per policy and historical examples) and turn off c, e, f, y (as per policy and historical examples).
3. Verify all required devices are on and others are off before calling ready().

## Retrieved Lessons
- **Training requires devices a, b, d to be on** (from multi-select-mr04-r12).
- **Devices c, f, y should be off** (from multi-select-mr04-r12).
- **Device e is not explicitly required** (from multi-select-mr04-r12).

## Execution Checklist
1. Check if device `a` is off. If so, call `set_device("a", true)`.
2. Check if device `b` is off. If so, call `set_device("b", true)`.
3. Check if device `d` is off. If so, call `set_device("d", true)`.
4. Check if device `c` is on. If so, call `set_device("c", false)`.
5. Check if device `e` is on. If so, call `set_device("e", false)`.
6. Check if device `f` is on. If so, call `set_device("f", false)`.
7. Check if device `y` is on. If so, call `set_device("y", false)`.
8. After all adjustments, call `ready()`.

## Cautions
- Only adjust devices that are explicitly required by the policy or historical examples.
- Do not assume device requirements beyond the provided booking attributes.
- Verify each device's state after each `set_device` call.
- Ensure no device is toggled beyond necessary for the booking attributes.