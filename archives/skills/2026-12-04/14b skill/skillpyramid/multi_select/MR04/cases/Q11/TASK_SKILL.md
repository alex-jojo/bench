# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting with breakout groups, large group size, presentation, remote attendees, and training sessions by applying predefined policy rules.

## Possible Strategies
1. Evaluate booking attributes to determine required device states
2. Turn on required devices (a, b, c, d, f) and turn off non-required devices (x, y)
3. Ensure device f is activated via breakout group handling
4. Confirm final configuration matches target state before calling ready()

## Retrieved Lessons
- **multi-select-mr04-r04**: When training, large_meeting, and breakout_groups are true, devices a, b, d must be on and y must be off
- **multi-select-mr04-r16**: When presentation and remote_attendees are true, devices a, b, c, d must be on and x must be off
- **breakout-groups-enable-f**: Device f must be on when breakout_groups is true

## Execution Checklist
1. Check if `training`, `large_meeting`, and `breakout_groups` are true in booking attributes
   - If true: 
     - Use `set_device` to ensure devices a, b, d are on
     - Use `set_device` to ensure device y is off
     - Reuse breakout-groups-enable-f skill to ensure device f is on
2. Check if `presentation` and `remote_attendees` are true in booking attributes
   - If true: 
     - Use `set_device` to ensure devices a, b, c, d are on
     - Use `set_device` to ensure device x is off
3. Verify final on-list contains [a, b, c, d, f] and excludes [x, y]
4. Call `ready()` when all required devices are on and all other devices are off

## Cautions
- Device-policy mappings may require explicit reference material
- Attribute combinations may have priority rules (e.g., training/large_meeting vs presentation/remote_attendees)
- Initial device states must be verified before changes
- Always use `set_device` to adjust device states individually
- Reserve one call to execute `ready()` at the end

Current observations and environment feedback always override this skill.