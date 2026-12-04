# Breakout Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for breakout groups, presentations, and remote attendees using the room setup policy and delegation to breakout-groups-configuration.

## Possible Strategies
1. Apply breakout-groups-configuration for breakout_groups=true (devices a/b on, d/x off)
2. Ensure presentation/remote_attendees requirements are met (devices a/b/c/d on, f/x off)
3. Verify all non-required devices are off
4. Call ready() when configuration is complete

## Retrieved Lessons
- breakout-groups-configuration: Sets devices a and b to on, d and x to off when breakout_groups is true
- multi-select-mr09-r16: When presentation and remote_attendees are true, requires a, b, c, d on and f, x off

## Execution Checklist
1. Check current device states (initial on-list: a, b, d, e)
2. Apply breakout-groups-configuration:
   - Set devices a and b to on (if not already on)
   - Set devices d and x to off (if not already off)
3. For presentation/remote_attendees requirements:
   - Set device c to on (if not already on)
   - Set device f to off (if not already off)
4. Ensure device e is off (not covered by retrieved skills, assume off if not required)
5. Verify all non-required devices are off (e.g., x, f, e)
6. Call ready() when all required devices are on and others are off

## Cautions
- Device e's state is not explicitly covered by retrieved skills - assume off if not required
- Conflicting requirements between breakout-groups-configuration and presentation/remote_attendees may require prioritization
- Verify final state matches policy requirements for all active attributes (breakout_groups, presentation, remote_attendees)
- If initial state already matches target, call ready() immediately

Current observations and environment feedback always override this skill.