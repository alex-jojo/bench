# Breakout Presentation Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional device configuration for meeting rooms with breakout groups and presentations, ensuring required devices are on and others are off based on booking attributes.

## Possible Strategies
1. Assess booking attributes (breakout_groups = true, presentation = true)
2. Apply attribute-specific rules from historical records:
   - For breakout_groups: 
     - Turn off devices d and x (per multi-select-mr12-r01)
     - Turn on device f (per multi-select-mr12-r01)
   - For presentation: 
     - Ensure device a is on (per multi-select-mr12-r20)
3. Verify current device states against target configuration
4. Adjust devices incrementally using set_device
5. Confirm setup with ready() when all targets are met

## Retrieved Lessons
- **conditional-device-configuration**: Provides abstract framework for attribute-based device configuration
- **multi-select-mr12-r01**: When breakout_groups is true, devices d and x must be off, and device f must be on
- **multi-select-mr12-r20**: When presentation is true, device a must be on; when breakout_groups is true, devices f, x, y must be off

## Execution Checklist
1. **Initial State Check**: Current on devices are a, b, d, e
2. **Breakout Groups Configuration**:
   - Turn off device d (currently on) as required by breakout_groups
   - Turn on device f (currently off) as required by breakout_groups
3. **Presentation Configuration**:
   - Confirm device a is on (already on)
4. **Other Devices**:
   - Ensure devices c, x, y are off (initial state assumes they are off)
5. **Final Verification**:
   - All required devices (a, b, e, f) must be on
   - Non-required devices (c, d, x, y) must be off
   - Call ready() only when target state is fully achieved

## Cautions
- Conflicting rules from different historical records (e.g., device f should be on/off for breakout_groups)
- Device requirements may vary by venue; must validate against current observation and policy constraints
- Single-episode evidence may not confirm generalizable rules (e.g., device e's status in breakout_groups scenarios)
- If device state adjustments fail (ok = false), re-evaluate configuration and consider alternative attribute prioritization

Current observations and environment feedback always override this skill.