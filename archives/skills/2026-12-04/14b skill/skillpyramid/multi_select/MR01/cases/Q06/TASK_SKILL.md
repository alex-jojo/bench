# Meeting Room Breakout & Remote Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration policy enforcement for breakout groups and remote attendees scenarios.

## Possible Strategies
1. Evaluate device requirements based on breakout_groups and remote_attendees attributes
2. Apply rule: When breakout_groups is true, devices a and b must be on (per R01 evidence)
3. Apply rule: When breakout_groups is true, devices x must be off (per R01 evidence)
4. Verify all non-required devices are powered off
5. Confirm setup with ready() call when target state is achieved

## Retrieved Lessons
- From R01: Breakout groups require devices a and b to be on, all others off
- From R20: Breakout groups may require additional devices (c, e) but this is context-dependent
- From R07: Device y should be off when breakout_groups is true
- From R15: Remote attendees may correlate with activating devices a, b, e

## Execution Checklist
1. Check current device state: a and x are on
2. Turn off device x (required for breakout_groups per R01)
3. Turn on device b (required for breakout_groups per R01)
4. Verify no other devices are on (if any are on, turn them off)
5. Confirm all required devices (a, b) are on and others are off
6. Call ready() when target state is achieved

## Cautions
- Device requirements for breakout_groups may vary by context (R20 shows c, e sometimes required)
- Remote_attendees may require additional devices not explicitly identified in historical records
- A single example cannot confirm universal rules (R01's rule may not apply if other attributes are true)
- Always verify device states after each change to avoid exceeding call limits

Current observations and environment feedback always override this skill.