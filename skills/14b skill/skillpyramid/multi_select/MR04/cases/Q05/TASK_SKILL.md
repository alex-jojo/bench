# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Meeting Room Configuration for bookings with remote attendees

## Possible Strategies
Determine required devices based on remote_attendees attribute, ensure only those devices are powered on, and validate against the fixed setup policy

## Retrieved Lessons
- multi-select-mr04-r16: Breakout group handling patterns for remote attendees suggest device state changes based on remote_attendees status
- multi-select-mr04-r05: Specific device configuration for remote attendees indicates device x should be turned off when remote_attendees is true
- multi-select-mr04-r07: Training setup considerations for remote sessions reinforce the need to disable non-essential devices

## Execution Checklist
1. Verify current device state (initially "a" and "x" are on)
2. Turn off device "x" if it is on (non-essential for remote attendees)
3. Confirm no other devices need to be modified based on current booking attributes (presentation: false, training: false, large_meeting: false, breakout_groups: false)
4. Call ready() when all required devices are on and non-required devices are off

## Cautions
- Device mappings to attributes are not explicitly defined, requires inference from historical patterns
- Must avoid over/under-powering based on incomplete attribute analysis
- Must respect the 12-call limit

Current observations and environment feedback always override this skill.