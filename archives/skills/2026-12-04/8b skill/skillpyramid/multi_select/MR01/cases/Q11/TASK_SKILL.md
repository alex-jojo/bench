# Room Configuration with Attribute-Driven Device Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for bookings with breakout groups, large meetings, presentations, remote attendees, and training by applying attribute-driven device policies. Ensures required devices are on and non-essential devices are off.

## Possible Strategies
1. Apply training/large_meeting rules (devices a, b, e must be on)
2. Explicitly disable non-essential devices (f, y)
3. Verify presentation/remote_attendees requirements
4. Confirm all required devices are on and others are off

## Retrieved Lessons
- **Training + Breakout Groups**: Explicitly disable devices 'd' and 'f' if on (from multi-select-mr01-r19)
- **Large Meeting**: Ensure device 'x' remains on (from multi-select-mr01-r04)
- **Remote Attendees/Presentation**: No additional device rules needed (from multi-select-mr01-r17)
- **Device Prioritization**: Training requires 'a' and 'b' to be on, large meeting requires 'e' to be on (from multi-select-mr01-r04)

## Execution Checklist
1. **Check Initial State**: 
   - Devices x and y are on (from initial observation)
   - Other devices (a, b, c, d, e, f) are off

2. **Enable Required Devices**:
   - Set device 'a' to on (training requirement)
   - Set device 'b' to on (training requirement)
   - Set device 'e' to on (large meeting requirement)
   - Ensure device 'x' remains on (large meeting requirement)

3. **Disable Non-Essential Devices**:
   - Set device 'y' to off (explicitly disabled for training)
   - Set device 'f' to off (explicitly disabled for training)

4. **Verify Final State**:
   - Confirm devices a, b, e, and x are on
   - Confirm devices y and f are off
   - Call ready() when all required devices are on and others are off

## Cautions
- Assumes policy consistency across devices
- May require multiple iterations for complex attribute overlaps
- Explicitly disables 'y' and 'f' regardless of other attributes
- Prioritizes training/large_meeting requirements over other attributes

Current observations and environment feedback always override this skill.