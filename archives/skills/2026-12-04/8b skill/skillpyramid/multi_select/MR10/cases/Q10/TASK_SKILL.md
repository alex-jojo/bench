# Configure Presentation and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting with breakout groups, presentation, and remote attendees by enforcing the correct device states based on the booking attributes.

## Possible Strategies
1. Verify booking attributes: breakout_groups=true, presentation=true, remote_attendees=true
2. Apply policy rules for presentation and remote attendees:
   - Turn on devices a, b, c, d
   - Turn off devices f and x
3. Handle breakout groups requirements:
   - Ensure devices a and b are on (already satisfied)
   - Ensure device y is off (already satisfied as not in initial on-list)
4. Confirm all required devices are on and others are off

## Retrieved Lessons
- When presentation and remote_attendees are true, devices a, b, c, d must be on (from multi-select-mr10-r16)
- Device f must be off when presentation is true (from multi-select-mr10-r16)
- Breakout groups require devices a and b to be on (from activate-a-b-deactivate-y)
- Device y must be off when breakout_groups is true (from configure-training-breakout-groups)

## Execution Checklist
- [ ] Verify presentation=true, remote_attendees=true, breakout_groups=true
- [ ] Check initial device states: a, b, c, d, f are on
- [ ] Turn off device f if it is on
- [ ] Confirm devices a, b, c, d are on
- [ ] Confirm devices f, x, y are off
- [ ] Call ready() when all devices match the target configuration

## Cautions
- The initial state may already match the target configuration
- Device x may not be in the initial on-list and requires verification
- Policy rules may have dependencies on unobserved attribute combinations
- Always verify device states after each modification

Current observations and environment feedback always override this skill.