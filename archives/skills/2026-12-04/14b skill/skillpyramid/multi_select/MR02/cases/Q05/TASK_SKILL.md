# Remote Attendee Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Meeting-room configuration for bookings with remote attendees, applying venue policy to ensure required devices are on and others are off.

## Possible Strategies
1. Identify devices required by the venue policy for remote_attendees=true
2. Verify current device states against target configuration
3. Adjust switches to achieve target state
4. Confirm readiness when all devices match target

## Retrieved Lessons
- multi-select-mr02-r05: Breakout group and remote attendee device requirements
- multi-select-mr02-r10: Presentation and large-meeting device configuration patterns
- multi-select-mr02-r09: Room setup with remote attendee delegation logic

## Execution Checklist
1. Verify booking attributes: remote_attendees=true (others false)
2. Check initial device state: devices a and x are on
3. Apply policy for remote_attendees=true:
   - Ensure required devices (a, x) remain on
   - Ensure non-required devices (b, c, d, e, f, y) are off
4. If any device is in incorrect state, use set_device() to correct it
5. After all devices match target state, call ready()

## Cautions
- Device requirements may depend on multiple attributes
- Must verify policy rules for each device individually
- Cannot assume device functions without catalog information
- If no policy rules apply to current attributes, maintain initial state
- Only apply rules from retrieved skills that match current attributes

Current observations and environment feedback always override this skill.