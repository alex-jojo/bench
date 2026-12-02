# Setup Meeting Room for MR10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with breakout groups, presentation, and remote attendees. Adjust device states based on policy and booking attributes.

## Possible Strategies
1. **Identify required devices** based on booking attributes (breakout_groups, presentation, remote_attendees).
2. **Adjust device states** to match the policy: turn on required devices, turn off non-required ones.
3. **Confirm readiness** by calling `ready()` after all adjustments.

## Retrieved Lessons
- **Breakout_groups (true)** requires devices `b`, `d`, and `f` to be on (from multi-select-mr10-r20).
- **Presentation (true)** and **remote_attendees (true)** require devices `a`, `b`, and `e` to be on (from multi-select-mr10-r15).
- **Device e** is not required in this booking and should be turned off (from multi-select-mr10-r17).

## Execution Checklist
1. **Check device f**: If off, turn it on.
2. **Check device e**: If on, turn it off.
3. **Call ready()** once all adjustments are complete.

## Cautions
- Assume device catalog mappings align with attribute requirements.
- If device `f` is not required, it may need to be turned off despite initial state.
- Always verify device states against the final on-list after adjustments.