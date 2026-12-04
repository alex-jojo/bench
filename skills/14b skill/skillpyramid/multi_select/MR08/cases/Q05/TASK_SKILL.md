# Meeting Room Remote Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for remote attendees (remote_attendees: true) by turning on required devices and turning off others, following the venue's setup policy.

## Possible Strategies
1. Identify required devices based on remote_attendees being true.
2. Turn on devices a, b, d, e if not already on.
3. Turn off devices x, y, and f if they are on.
4. Confirm readiness with ready() after all adjustments.

## Retrieved Lessons
- From multi-select-mr08-r07: When remote_attendees is true, devices a, b, d, e should be on, and devices x, y, f should be off.
- From multi-select-mr08-r20: Turning off x and y is critical for remote setups.
- From multi-select-mr08-r13: Device f state depends on breakout_groups, which is false here, so f should be off.

## Execution Checklist
1. Check current device states. If x is on, turn it off using set_device.
2. Ensure devices a, b, d, e are on. If any are off, use set_device to turn them on.
3. If y or f are on (even if not in initial on-list), explicitly turn them off using set_device.
4. After all required devices are on and others are off, call ready() to confirm readiness.

## Cautions
- Only apply this configuration when remote_attendees is true and other attributes (presentation, training, large_meeting, breakout_groups) are false.
- Verify each device state change individually, as setting a device to its current state has no effect.
- If any device fails to change state (ok: false), reattempt the adjustment before proceeding.

Current observations and environment feedback always override this skill.