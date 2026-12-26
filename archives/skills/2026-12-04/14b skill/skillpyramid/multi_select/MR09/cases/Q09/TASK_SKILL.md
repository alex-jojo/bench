# Meeting Room Setup for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for large meetings with training sessions (large_meeting=true, training=true) based on fixed policy rules that map attributes to device requirements.

## Possible Strategies
1. Identify devices required to be on/off based on the combination of large_meeting=true and training=true attributes
2. Adjust devices one at a time using set_device()
3. Confirm readiness with ready() when all devices match target states

## Retrieved Lessons
- **multi-select-mr09-r07**: Breakout group configuration patterns for large meetings suggest devices a, b, c should be on when training is true
- **multi-select-mr09-r17**: Training session device requirements indicate devices e and y should be off when training is true
- **multi-select-mr09-r11**: Large meeting policy for disabling non-breakout devices (f and y) when breakout_groups is true, but applicable patterns may extend to general large meetings

## Execution Checklist
1. Check current device states: [c, e, f, y] are on
2. Apply policy rules for large_meeting=true and training=true:
   - Turn on devices a and b if not already on
   - Turn off devices e, f, and y if currently on
3. Verify all required devices are on and others are off using the updated on-list
4. Call ready() to confirm the room is set up correctly

## Cautions
- Device-specific policy rules are not explicitly documented in context
- Must avoid changing devices not mentioned in retrieved skills (e.g., d, g, h)
- Must not assume device functions beyond what's in retrieved skill patterns
- If breakout_groups were true, additional configuration would be required

Current observations and environment feedback always override this skill.