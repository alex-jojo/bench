# Meeting Room Setup for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large training sessions based on the venue policy, ensuring only required devices are powered on while respecting breakout group status.

## Possible Strategies
Evaluate device requirements based on large_meeting and training attributes, ensuring only necessary devices are powered on while respecting breakout group status. Use conditional device activation based on observed booking attributes.

## Retrieved Lessons
- breakout-groups-activate-a-b: Devices a/b are conditionally required based on breakout_groups status (not applicable here as breakout_groups is false)
- multi-select-mr10-r17: Large meetings require devices b and c to be on, and e to be off when breakout_groups is false
- multi-select-mr10-r06: Large meetings may require specific device configurations that overlap with training requirements

## Execution Checklist
1. Confirm current booking attributes: large_meeting=true, training=true, breakout_groups=false
2. Verify initial device state: ["c", "e", "f", "y"] are on
3. Execute the following device adjustments:
   - If device b is off, turn it on (required for large_meeting)
   - If device e is on, turn it off (required when breakout_groups is false)
   - If device f is on, turn it off (not required for large training)
   - If device y is on, turn it off (not required for large training)
4. Confirm all non-required devices (d, x, etc.) are off
5. Call ready() when all required devices (b, c) are on and all others are off

## Cautions
- Policy requirements are not explicitly defined, so decisions must rely on contextual patterns from retrieved skills
- Breakout group status (false here) affects device requirements
- Initial device states may need verification against inferred policy rules
- If any device adjustment fails (ok=false), retry the specific device command
- Only one ready() call should be reserved for final confirmation

Current observations and environment feedback always override this skill.