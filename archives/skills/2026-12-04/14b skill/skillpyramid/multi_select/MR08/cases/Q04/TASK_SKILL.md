# Meeting Room Breakout Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for breakout groups, presentations, and remote attendees based on venue policy rules derived from historical room setup patterns.

## Possible Strategies
1. Analyze booking attributes (breakout_groups, presentation, remote_attendees) to determine required device states
2. Apply breakout group handling rules that require device f to be on when breakout_groups is true
3. Execute changes one device at a time following the one-switch-at-a-time constraint
4. Verify all required devices are on and others are off before calling ready()

## Retrieved Lessons
- Breakout group handling requires device f to be on when breakout_groups is true (from multi-select-mr08-r17, r13, r03)
- When presentation and remote_attendees are true, devices a, b, c, d should be on and f/x should be off (from multi-select-mr08-r16)
- Device e should remain on unless training and large_meeting attributes are true (from multi-select-mr08-r03)

## Execution Checklist
1. Confirm current on-list: [a, b, d, e]
2. Check if breakout_groups is true (yes) → ensure device f is on
3. Check if presentation and remote_attendees are true (yes) → ensure devices a, b, c, d are on
   - Device c is currently off → turn on
   - Device f is currently off → turn on
4. Verify no conflicting rules apply (no training or large_meeting attributes true)
5. Ensure devices e, x, y remain off (initial state matches requirement)
6. Call ready() when all required devices are on and others are off

## Cautions
- Must resolve potential conflicts between breakout_groups (requires f on) and presentation/remote_attendees rules (suggest f off)
- Must respect one-switch-at-a-time execution constraint
- Must account for initial on-list devices (a, b, d, e) in policy evaluation
- Must not assume device states for attributes not explicitly referenced in retrieved skills

Current observations and environment feedback always override this skill.