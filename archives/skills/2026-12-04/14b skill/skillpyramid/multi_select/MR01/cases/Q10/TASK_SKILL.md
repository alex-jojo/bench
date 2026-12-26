# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room Setup Based on Meeting Attributes

## Possible Strategies
Determine device states by evaluating meeting attributes against the fixed setup policy, ensuring required devices are on and others are off before confirming readiness.

## Retrieved Lessons
- **multi-select-mr01-r07**: Breakout groups require devices `a` and `b` to be on, and device `y` to be off.
- **multi-select-mr01-r20**: Breakout groups require devices `a`, `c`, and `e` to be on, while `x` and `y` should be off.
- **multi-select-mr01-r15**: Device state adjustments for breakout groups, presentations, and remote attendees involve activating `a`, `b`, and `e` while deactivating `f` and `x`.

## Execution Checklist
1. **Parse Booking Attributes**: Confirm `breakout_groups`, `presentation`, and `remote_attendees` are true.
2. **Evaluate Device States**:
   - **Turn On**: Devices `a`, `b`, `c`, and `e` (based on breakout groups and presentation).
   - **Turn Off**: Devices `d`, `f`, `x`, and `y` (not required for current attributes).
3. **Adjust Devices One at a Time**:
   - If `e` is off, turn it on.
   - If `d` or `f` are on, turn them off.
   - Ensure `x` and `y` are off (if present).
4. **Verify Target State**:
   - Final on-list should be `[a, b, c, e]`.
5. **Call ready()** when all required devices are on and others are off.

## Cautions
- Adhere to the two-attribute limit per device (e.g., `a` may be required for both breakout groups and presentation).
- Avoid assuming device roles not explicitly tied to current attributes.
- Account for initial device states (e.g., `d` and `f` may need to be turned off even if initially on).

Current observations and environment feedback always override this skill.