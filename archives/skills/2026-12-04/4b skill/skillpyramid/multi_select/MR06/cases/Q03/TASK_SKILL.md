# Room Setup for Breakout and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a breakout group meeting with a presentation, ensuring devices are on/off based on booking attributes (breakout_groups, presentation).

## Possible Strategies
1. Identify devices required by breakout_groups and presentation attributes.
2. Adjust devices to match the policy: required devices on, others off.
3. Confirm readiness by calling `ready()` once all devices are correctly configured.

## Retrieved Lessons
- **Breakout groups (true)** require devices `a`, `b`, and `f` to be on (from multi-select-mr06-r01).
- **Presentation (true)** requires device `a` to be on (from multi-select-mr06-r13).
- Devices not explicitly tied to attributes (e.g., `d`, `x`) should be off (from multi-select-mr06-r09).

## Execution Checklist
1. **Check current on-list**: `a`, `b`, `d`, `e` are on.
2. **Adjust devices**:
   - Turn off `d` (not required by breakout_groups or presentation).
   - Turn on `f` (required by breakout_groups).
3. **Confirm readiness**:
   - Ensure `a`, `b`, `e`, `f` are on.
   - Ensure `d`, `x` are off.
4. Call `ready()` once all devices are correctly configured.

## Cautions
- Only adjust devices explicitly tied to booking attributes.
- Do not assume devices not mentioned in the policy are off.
- Verify final on-list matches policy requirements before calling `ready()`.