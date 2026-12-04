# Meeting Room Conditional Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional device configuration for meeting rooms based on booking attributes (breakout_groups, large_meeting, presentation, remote_attendees, training).

## Possible Strategies
1. Parse booking attributes to identify active conditions
2. Apply attribute-specific rules from historical records:
   - Breakout groups require specific device states (r01, r04)
   - Presentations and training sessions activate certain devices (r20, r12)
   - Remote attendees and large meetings influence device requirements (r17, r20)
3. Adjust devices sequentially while verifying state changes
4. Confirm completion with `ready()` when all required devices are on and others are off

## Retrieved Lessons
- From **multi-select-mr12-r20**: When presentation, remote_attendees, training, and breakout_groups are all true, devices a, b, c, d must be on while f, x, y must be off.
- From **multi-select-mr12-r01**: Breakout groups specifically require turning off d and x while turning on f.
- From **multi-select-mr12-r04**: When breakout_groups and training are true, a, b, f must be on while e and y must be off.

## Execution Checklist
1. Verify current booking attributes: breakout_groups=true, large_meeting=true, presentation=true, remote_attendees=true, training=true
2. Check initial device state: x and y are on
3. Apply configuration rules:
   - Turn on devices a, b, c, d (required by multi-select-mr12-r20)
   - Turn off devices x, y, f (required by multi-select-mr12-r20 and r01)
4. Validate state changes one device at a time
5. Confirm all required devices are on and non-required devices are off
6. Call `ready()` when target state is achieved

## Cautions
- Device configurations may depend on up to two attributes simultaneously
- Conflicts between attribute rules (e.g., breakout_groups vs training) require prioritization based on historical evidence
- Initial device states (x and y on) must be explicitly adjusted if they conflict with target configuration
- Always verify device state after each change to avoid cumulative errors

Current observations and environment feedback always override this skill.