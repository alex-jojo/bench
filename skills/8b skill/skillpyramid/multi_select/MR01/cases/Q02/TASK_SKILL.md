# Device Configuration for Presentation Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for presentations using attribute-driven rules, ensuring required devices are on and non-essential devices are off.

## Possible Strategies
1. Activate devices a, b, and c based on presentation attribute
2. Deactivate devices d, e, and others not required for presentations
3. Verify final state matches policy requirements

## Retrieved Lessons
- **attribute-driven-device-configuration**: For presentations, activate devices a, b, c and deactivate non-essential devices
- **multi-select-mr01-r16**: Presentation requires a, b, c to be on; other devices should be off
- **multi-select-mr01-r04**: Training and large meetings require specific device states, but these attributes are false in this case

## Execution Checklist
1. Check current device states: a, b, d, e are on
2. Activate device c (required for presentations)
3. Deactivate device d (non-essential for presentations)
4. Deactivate device e (non-essential for presentations)
5. Call ready() to confirm room readiness

## Cautions
- Assumes policy rules take precedence over initial device states
- Requires sequential device adjustments with individual set_device calls
- Verify each change before proceeding to next step
- Reserve final ready() call until all required devices are properly configured

Current observations and environment feedback always override this skill.