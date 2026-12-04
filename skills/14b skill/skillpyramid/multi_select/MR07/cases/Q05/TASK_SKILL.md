# Remote Attendees Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based room configuration for bookings with remote attendees (remote_attendees: true) using the venue's fixed setup policy.

## Possible Strategies
Evaluate booking attributes (remote_attendees=true) against device policy rules to determine required device states, adjust switches incrementally while monitoring feedback, and confirm readiness when all targets are met.

## Retrieved Lessons
- "attribute-based-device-configuration": Uses booking attributes to determine device states (e.g., remote_attendees + training)
- "multi-select-mr07-r13": Training + breakout_groups → activate devices b, c, e, f
- "multi-select-mr07-r05": breakout_groups + remote_attendees → activate d, e, f; deactivate c
- "multi-select-mr07-r10": remote_attendees + large_meeting → activate x
- "multi-select-mr07-r11": remote_attendees + training → activate b, d, e

## Execution Checklist
1. Confirm current booking attributes: remote_attendees=true, others false
2. Check for rules involving remote_attendees with other attributes (none active)
3. Evaluate if any rules apply to remote_attendees alone (no direct rule found)
4. Verify current on-list matches expected configuration for remote_attendees
5. If configuration is correct, call ready()

## Cautions
- No explicit rule for remote_attendees alone in retrieved skills
- Requires explicit device-policy mapping rules not provided in context
- Must handle potential errors during device adjustments
- Initial state may already be correct (a, x on) if no changes are required

Current observations and environment feedback always override this skill.