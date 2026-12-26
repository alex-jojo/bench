# Meeting Room Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a presentation meeting when breakout_groups is false, ensuring required devices are on and others are off.

## Possible Strategies
1. Evaluate device requirements based on presentation attribute
2. Adjust device states to match policy requirements for presentation mode
3. Verify all non-required devices are powered off
4. Confirm setup with ready() call

## Retrieved Lessons
- breakout-groups-configuration: Devices a, b, d should be configured based on breakout_groups status
- multi-select-mr09-r17: Presentation mode affects device configuration with specific device dependencies

## Execution Checklist
1. Confirm current booking attributes: presentation=true, breakout_groups=false
2. Verify initial device states: a, b, d, e are on
3. Determine required devices for presentation without breakout groups:
   - Devices a, b, d should remain on
   - Device e should be turned off (not required for presentation without breakout groups)
4. Execute device adjustments:
   - Call set_device("e", false) to turn off device e
5. Verify final state:
   - Devices a, b, d should be on
   - Device e should be off
6. Call ready() to confirm room is set up correctly

## Cautions
- Device policies are not explicitly defined, requiring inference from attribute combinations
- Breakout group status may override presentation-specific device requirements
- Must avoid unnecessary device toggles to conserve calls

Current observations and environment feedback always override this skill.