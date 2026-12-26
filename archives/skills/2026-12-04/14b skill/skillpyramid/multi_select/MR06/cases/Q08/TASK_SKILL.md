# Large Meeting Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large meetings (large_meeting=true) with no breakout groups (breakout_groups=false), remote attendees (remote_attendees=false), or training (training=false).

## Possible Strategies
1. Apply device configuration rules from retrieved skills for large meetings without breakout groups
2. Verify device states based on attribute combinations (large_meeting=true, others false)
3. Ensure required devices are on and non-required devices are off

## Retrieved Lessons
- breakout-group-device-configuration: Provides context for device configuration based on meeting attributes
- multi-select-mr06-r13: Suggests room setup patterns for large meetings
- multi-select-mr06-r19: Indicates device configuration patterns for large meetings (even without breakout groups)

## Execution Checklist
1. Confirm booking attributes: large_meeting=true, breakout_groups=false, remote_attendees=false, training=false
2. Apply configuration rules for large meetings without breakout groups:
   - Turn on devices **b** and **e** (if not already on)
   - Turn off devices **f** and **y** (if currently on)
3. Verify final state matches required on-list: [a, b, c, e] and off-list: [f, y, d, x]
4. Call ready() when all required devices are on and others are off

## Cautions
- Device requirements may depend on combinations of attributes not explicitly stated
- Must avoid turning off devices that are required for large meetings
- Need to verify device states incrementally with set_device calls

Current observations and environment feedback always override this skill.