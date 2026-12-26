# Room Setup for Meeting Attributes to Devices

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices based on meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using a fixed setup policy, ensuring required devices are on and others are off.

## Possible Strategies
1. Apply breakout group rules (a/b on, d/x off) as foundational setup
2. Add large meeting requirements (c on, f/y off)
3. Handle training and remote attendance (e on, y off)
4. Verify all device states match the target configuration

## Retrieved Lessons
- **Breakout Groups**: Always require a and b on, d and x off (from device-configuration-breakout-groups)
- **Large Meetings**: Require c on and f/y off (from room-setup-large-meeting-breakout-groups)
- **Training + Remote**: Require e on and y off (from multi-select-mr05-r14)
- **Presentation**: No direct device requirement but may influence e state (from multi-select-mr05-r03)

## Execution Checklist
1. **Verify initial state**: 
   - Devices on: x, y (from initial observation)
   - Devices off: a, b, c, d, e, f (assumed initial state)

2. **Turn off x** (required by breakout groups):
   - Use `set_device("x", false)`
   - Confirm x is off in the updated on-list

3. **Turn off y** (required by training + remote attendance):
   - Use `set_device("y", false)`
   - Confirm y is off in the updated on-list

4. **Turn on a** (required by breakout groups):
   - Use `set_device("a", true)`
   - Confirm a is on in the updated on-list

5. **Turn on b** (required by breakout groups):
   - Use `set_device("b", true)`
   - Confirm b is on in the updated on-list

6. **Turn on c** (required by large meeting):
   - Use `set_device("c", true)`
   - Confirm c is on in the updated on-list

7. **Turn on e** (required by training + remote attendance):
   - Use `set_device("e", true)`
   - Confirm e is on in the updated on-list

8. **Turn off f** (required by large meeting):
   - Use `set_device("f", false)`
   - Confirm f is off in the updated on-list

9. **Final verification**:
   - Ensure on-list includes: a, b, c, e
   - Ensure off-list includes: d, x, y, f
   - Call `ready()` when all device states match the target configuration

## Cautions
- Conflicting initial states (e.g., x already on but policy requires off)
- Limited calls (12 total including final ready())
- Need to verify each device change through observation feedback
- If any device is already in the correct state, avoid unnecessary toggling
- The policy may require additional devices for breakout groups (e.g., d or f) that aren't explicitly mentioned in this skill

Current observations and environment feedback always override this skill.