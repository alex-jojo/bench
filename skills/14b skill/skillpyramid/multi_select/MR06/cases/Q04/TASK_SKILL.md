# Meeting Room Configuration for Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Toggle devices according to breakout group requirements when presentation and remote attendees attributes are true, using attribute-specific device configuration rules.

## Possible Strategies
Apply breakout group device configuration rules for (presentation=true, remote_attendees=true) combination, ensuring d and f are on, c is off, and other non-required devices are powered off.

## Retrieved Lessons
- breakout-group-device-configuration: Provides foundation for breakout group device state determination with rules for (presentation=true, remote_attendees=true)
- multi-select-mr06-r06: Integrates presentation and remote attendee requirements with breakout group rules
- multi-select-mr06-r13: Offers additional context for room setup with breakout group delegation

## Execution Checklist
1. Verify current booking attributes: breakout_groups=true, presentation=true, remote_attendees=true
2. Apply breakout group configuration for (presentation=true, remote_attendees=true):
   - Ensure devices **d** and **f** are on
   - Ensure device **c** is off
3. Power off any non-required devices:
   - Turn off devices **a**, **b**, and **e** if they are currently on
4. Confirm all required devices are on and non-required devices are off
5. Call `ready()` when target state is achieved

## Cautions
- Device catalog specifics not fully provided in context
- Policy implementation depends on implicit attribute-device mappings
- Requires careful state tracking to avoid exceeding 12 allowed calls
- Initial device state (a, b, d, e on) may require multiple set_device calls to correct

Current observations and environment feedback always override this skill.