# Meeting Room Breakout Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for breakout groups, presentations, and remote attendees according to the fixed setup policy

## Possible Strategies
Determine device states based on breakout_groups, presentation, and remote_attendees attributes using policy rules, leveraging breakout group configuration patterns from retrieved skills

## Retrieved Lessons
- Breakout group configuration requires a, b, f on and d, x, y off (from breakout-group-device-configuration)
- Presentation with remote attendees requires a, b, c, d on and x, y off (from multi-select-mr11-r16)
- When breakout_groups is true, breakout group configuration takes precedence over other rules

## Execution Checklist
1. Verify current device states: a, b, d, e are on
2. Apply breakout group configuration:
   - Ensure a, b, f are on (turn f on if not already on)
   - Ensure d, x, y are off (turn d off if not already off)
3. Confirm all required devices are in their target states:
   - a, b, f must be on
   - d, x, y must be off
   - e can remain on as it's not restricted by breakout group rules
4. Call ready() when all target states are achieved

## Cautions
- Must verify device requirements against policy rules, not initial state
- Limited to 12 calls including verification steps
- Breakout group configurations may require specific device combinations that override other rules
- If any device change fails, recheck the state and retry

Current observations and environment feedback always override this skill.