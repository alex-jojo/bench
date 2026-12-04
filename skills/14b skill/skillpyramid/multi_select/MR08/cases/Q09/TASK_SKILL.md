# Meeting Room Setup Policy for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large meetings with training sessions according to the fixed setup policy, adjusting devices based on booking attributes.

## Possible Strategies
Determine device states based on booking attributes (training=true, large_meeting=true) using inferred rules from retrieved skills, adjusting devices to match policy requirements.

## Retrieved Lessons
- multi-select-mr08-r19: Device e and y handling during training
- multi-select-mr08-r05: Large meeting device configuration patterns
- multi-select-mr08-r04: Training session device state rules

## Execution Checklist
1. **Check booking attributes**: Confirm `training: true` and `large_meeting: true` with `breakout_groups: false`
2. **Adjust device c**: Turn off device `c` because `presentation: false` (per multi-select-mr08-r05)
3. **Adjust device d**: Turn on device `d` because `large_meeting: true` (per multi-select-mr08-r05)
4. **Adjust device f**: Turn off device `f` because `breakout_groups: false` (no rule requires it to be on)
5. **Confirm device e**: Ensure device `e` remains on (required for training sessions)
6. **Confirm device y**: Leave device `y` on (no rule requires it to be off in this configuration)
7. **Verify final state**: All required devices (d, e) are on; non-required devices (c, f) are off
8. **Call ready()**: When all required devices are on and others are off

## Cautions
- Policy rules are inferred from skill patterns; actual device requirements may vary
- Breakout groups being false may affect device f state
- Initial device states may conflict with policy requirements (e.g., device c is initially on but must be off)
- Ensure all device state changes are done one at a time with proper verification

Current observations and environment feedback always override this skill.