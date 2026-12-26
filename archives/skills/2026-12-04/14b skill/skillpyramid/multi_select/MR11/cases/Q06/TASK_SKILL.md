# Meeting Room Breakout Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for breakout groups with remote attendees by applying attribute-based device policies.

## Possible Strategies
1. Apply breakout-group-device-configuration to handle breakout groups
2. Verify device states for remote attendees and other attributes
3. Ensure all required devices are on and non-required devices are off

## Retrieved Lessons
- breakout-group-device-configuration: Toggles specific switches for breakout groups (a/b/f on, d/x/y off)
- multi-select-mr11-r07: Ensures device y is off when remote_attendees and large_meeting are true
- multi-select-mr11-r17: Handles large remote presentations with breakout group reuse

## Execution Checklist
1. Confirm breakout_groups is true (current profile)
2. Apply breakout-group-device-configuration:
   - Ensure devices a, b, f are on
   - Ensure devices d, x, y are off
3. Verify remote_attendees is true (current profile)
4. Check if large_meeting is true (current profile: false, so no action needed)
5. Confirm all non-breakout devices are in correct state (no specific rules apply beyond breakout configuration)
6. Call ready() when all devices match target states

## Cautions
- Requires explicit device catalog knowledge for precise switch control
- May need to verify device states iteratively due to limited feedback
- Ensure no conflicting rules apply from other attributes (training, presentation)
- If device states don't match expected configuration after applying breakout-group rules, investigate other attribute combinations

Current observations and environment feedback always override this skill.