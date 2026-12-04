# Breakout Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Adjust device states for a meeting with breakout groups, presentation, and remote attendees according to the venue's fixed setup policy.

## Possible Strategies
1. Apply breakout-groups-configuration rules to set devices a/b on and d/x off
2. Apply presentation/remote-attendees rules to ensure a/b/c/d on and f/x off
3. Verify all required devices are on and others are off

## Retrieved Lessons
- Breakout groups configuration requires devices a/b on and d/x off (from breakout-groups-configuration)
- Presentation/remote attendees configuration requires a/b/c/d on and f/x off (from multi-select-mr09-r16)
- When multiple rules apply, prioritize breakout-groups-configuration for d/x state (from multi-select-mr09-r16)

## Execution Checklist
1. Check current device states (a,b,c,d,f are on)
2. Turn off device d (breakout_groups requires it off)
3. Turn off device f (presentation/remote_attendees requires it off)
4. Verify x is off (no explicit mention in initial observation)
5. Confirm a,b,c are on (already on in initial state)
6. Call ready() when all required devices are on and others are off

## Cautions
- Device x state not explicitly mentioned in initial observation - assume off if not listed
- Conflicting rules for device d (breakout_groups vs presentation/remote_attendees) resolved by prioritizing breakout_groups configuration
- Always verify final state before calling ready()

Current observations and environment feedback always override this skill.