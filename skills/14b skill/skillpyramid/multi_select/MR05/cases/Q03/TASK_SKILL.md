# Meeting Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration based on booking attributes (breakout_groups, presentation) to ensure devices are in the correct state for meetings with breakout groups and presentations.

## Possible Strategies
Evaluate booking attributes to determine required device states per fixed policy, adjust switches iteratively, and confirm with ready() when target state is achieved.

## Retrieved Lessons
- **room-configuration-policy**: Abstract schema for attribute-driven device state rules.
- **multi-select-mr05-r01**: Breakout groups require devices a and b to be on, and devices d/x to be off.
- **multi-select-mr05-r09**: Presentation requires device a to be on; remote_attendees=false and breakout_groups=false require devices d/x to be off.
- **multi-select-mr05-r16**: Presentation and remote_attendees together require devices a, b, c, d to be on, but remote_attendees is false here.

## Execution Checklist
1. **Parse booking attributes**: breakout_groups=true, presentation=true, remote_attendees=false, training=false, large_meeting=false.
2. **Determine device states**:
   - **Device a**: Required for presentation (r09) and breakout_groups (r01) → **on**.
   - **Device b**: Required for breakout_groups (r01) → **on**.
   - **Device d**: Should be off when breakout_groups=true (r01) and remote_attendees=false (r09) → **off**.
   - **Device e**: No rule specifies requirement → **off**.
3. **Adjust devices**:
   - If device d is on, turn it off.
   - If device e is on, turn it off.
4. **Confirm setup**: Call ready() when all required devices (a, b) are on and others (d, e) are off.

## Cautions
- Policy may require consulting device catalog for exact switch mappings.
- Must limit device state decisions to at most two attributes per device.
- Requires careful tracking of initial states to avoid unnecessary changes.
- If a device's state is not explicitly required by any rule, assume it should be off unless evidence suggests otherwise.

Current observations and environment feedback always override this skill.