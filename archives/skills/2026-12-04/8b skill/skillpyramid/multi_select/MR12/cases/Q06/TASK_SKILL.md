# Configure Room Devices Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (breakout_groups, remote_attendees) and ensure required devices are on while others are off.

## Possible Strategies
1. Evaluate booking attributes (breakout_groups, remote_attendees)
2. Apply device rules based on attribute combinations
3. Adjust switches one at a time using set_device
4. Confirm final configuration with ready()

## Retrieved Lessons
- Use booking attributes to determine device states
- Apply rules in the order: training → breakout_groups → remote_attendees → presentation → large_meeting
- Handle conflicts by following the policy's priority order
- Always verify final state matches required devices

## Execution Checklist
1. **Check Current State**: Confirm devices a and x are on (initial observation)
2. **Apply Breakout Groups Rules**:
   - Turn on devices b and d
   - Turn off devices f and y
3. **Apply Remote Attendees Rules**:
   - Turn on devices a, d, f
   - Turn off devices f and x
4. **Verify Final State**:
   - Required devices: a, b, d
   - Non-required devices: x, f, y
5. **Confirm Setup**: Call ready() when all adjustments are complete

## Cautions
- Conflicts between rules must follow the policy's priority order
- Ensure no device is toggled more than once unnecessarily
- Verify final state matches the target configuration before calling ready()
- The initial observation may require adjustments to device states

Current observations and environment feedback always override this skill.