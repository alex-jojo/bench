# Setup Large Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a large meeting based on booking attributes, ensuring required devices are on and others are off.

## Possible Strategies
1. Activate device d for large meetings
2. Deactivate device f when breakout groups are disabled
3. Maintain devices c and e as always-on
4. Deactivate device y if not required for large meetings

## Retrieved Lessons
- **multi-select-mr07-r18**: When large_meeting is true, activate device d and f (but f is overridden by breakout_groups status)
- **multi-select-mr07-r08**: When breakout_groups is false, device f must be off
- **multi-select-mr07-r17**: Devices c and e are always on for large meetings
- **enable-devices-a-b-for-breakout-groups**: Not applicable as breakout_groups is false

## Execution Checklist
1. **Check device d**: 
   - If off → set_device("d", true)
2. **Check device f**: 
   - If on → set_device("f", false)
3. **Check device y**: 
   - If on → set_device("y", false)
4. **Verify state**:
   - Confirm devices c, e, d are on
   - Confirm devices f, y are off
5. **Final confirmation**: 
   - Call ready() when all required devices are on and others are off

## Cautions
- Device y's status is not explicitly defined in any policy, so it's assumed to be non-essential for large meetings
- Always verify device states after each modification
- The initial observation shows devices c, e, f, y are on - this skill will correct f and y while ensuring d is on
- If device d is already on, no action is needed for it

Current observations and environment feedback always override this skill.