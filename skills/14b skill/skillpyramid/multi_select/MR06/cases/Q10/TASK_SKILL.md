# Meeting Room Breakout Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for breakout groups with presentation and remote attendees, applying attribute-specific device rules and delegating to breakout group configuration logic.

## Possible Strategies
1. Apply breakout group device configuration rules when breakout_groups is true
2. Enforce presentation/remote attendees rules (d/f on, c off)
3. Verify all required devices are on and prohibited devices are off
4. Confirm readiness when target state is achieved

## Retrieved Lessons
- Breakout group configuration requires checking attribute combinations (presentation=true, remote_attendees=true) to determine device states
- Presentation with remote attendees requires d and f on, c off (unless overridden by breakout group rules)
- When breakout_groups is true, device configuration must follow specific attribute combination rules

## Execution Checklist
1. Confirm current attributes: breakout_groups=true, presentation=true, remote_attendees=true
2. Apply breakout group device configuration rules for (presentation=true, remote_attendees=true):
   - Turn on devices d and f (already on)
   - Turn off device c (currently on)
3. Verify:
   - Devices a, b, d, f remain on (initial state matches target)
   - Device c is turned off
   - No other devices are affected
4. Call ready() when all required devices are on and prohibited devices are off

## Cautions
- Only modify devices specified by attribute rules (avoid changing a, b, d, f unless required)
- Prioritize breakout group rules over general presentation rules when both apply
- Confirm device states match target before calling ready()

Current observations and environment feedback always override this skill.