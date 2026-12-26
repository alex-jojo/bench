# Room Setup Based on Breakout and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for breakout groups and presentation, ensuring devices are on based on booking attributes and off for others.

## Possible Strategies
1. Identify devices required by breakout_groups and presentation attributes.
2. Adjust device states to match policy: activate required devices, deactivate others not tied to attributes.
3. Confirm all required devices are on and others are off.

## Retrieved Lessons
- **Room Setup Policy**: Devices are required by at most two attributes. Breakout groups require d, e, f; presentation requires a.
- **Breakout Groups**: Devices d, e, f must be on.
- **Presentation**: Device a must be on.
- **Policy Exceptions**: Devices not tied to attributes remain in initial state (e.g., b).

## Execution Checklist
1. **Check Initial State**: Devices a, b, d, e are on.
2. **Required Devices**:
   - **Breakout Groups (true)**: d, e must be on (already on).
   - **Presentation (true)**: a must be on (already on).
3. **Non-Required Devices**:
   - **b**: Not tied to any attribute (initially on, remains on per policy).
   - **f**: Not required (initially off, remains off).
4. **Adjust Devices**:
   - No changes needed for a, d, e (already on).
   - b remains on (not required).
   - f remains off (not required).
5. **Final Verification**:
   - All required devices (a, d, e) are on.
   - Non-required devices (b, f) are off.
   - Call `ready()` to confirm the room is ready.

## Cautions
- Avoid toggling devices not tied to attributes (e.g., b).
- Verify initial states against policy before adjustments.
- If all switches start correct, the room can succeed with zero process points.
- Current observations and environment feedback always override this skill.