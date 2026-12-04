# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room setup policy for MR05 based on booking attributes (breakout_groups, presentation, remote_attendees) to ensure correct device states.

## Possible Strategies
1. Evaluate booking attributes to identify active conditions (breakout_groups=true, presentation=true, remote_attendees=true)
2. Apply attribute-specific device configuration rules from historical records
3. Adjust devices incrementally using set_device
4. Confirm readiness with ready() when target state is achieved

## Retrieved Lessons
- **room-configuration-policy**: Attribute-driven device state determination based on booking attributes
- **multi-select-mr05-r01**: Breakout groups require devices a and b to be on
- **multi-select-mr05-r16**: When presentation and remote_attendees are true, devices a, b, c, d must be on
- **multi-select-mr05-r17**: Presentation requires a on, remote_attendees requires d on

## Execution Checklist
1. **Initial State Check**: Confirm current on-list is [a, b, d, e]
2. **Attribute Evaluation**: 
   - breakout_groups=true → require a and b on (already satisfied)
   - presentation=true and remote_attendees=true → require a, b, c, d on (c needs activation)
   - remote_attendees=true → d must remain on (already satisfied)
3. **Device Adjustments**:
   - Activate device c (currently off)
   - Deactivate device e (currently on)
4. **Final Validation**:
   - Ensure only a, b, c, d are on
   - Confirm no other devices are active
5. **Completion**: Call ready() when target state is achieved

## Cautions
- Device c activation is inferred from r16 but not explicitly confirmed in other records
- Device e deactivation conflicts with r17's breakout_groups=true condition (which doesn't explicitly address e)
- Requires iterative adjustments rather than bulk changes
- Single episode evidence may not cover all attribute combinations

Current observations and environment feedback always override this skill.