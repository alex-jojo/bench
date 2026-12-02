# Large Meeting Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration for large meetings based on fixed setup policy and device state verification.

## Possible Strategies
1. Identify devices required for large meetings using historical patterns
2. Compare current on-list with target configuration
3. Adjust devices to match target state
4. Confirm readiness when all requirements are met

## Retrieved Lessons
- From multi-select-mr01-r07: Device e appears to be required for large meetings, as it was already on in initial state and remained on in final state
- From multi-select-mr01-r19: When large_meeting is true, devices a, c, e should be on
- From multi-select-mr01-r09: For large_meeting scenarios, devices a, b, c, e are often required when presentation is also true, though this is not explicitly confirmed for large_meeting alone

## Execution Checklist
1. Verify current on-list matches initial observation: [c, e, f, y]
2. Determine target state based on large_meeting attribute:
   - Required devices: a, c, e (based on historical patterns)
   - Non-required devices: f, y (should be off)
3. Execute device adjustments:
   - If a is off: set_device(a, true)
   - If f is on: set_device(f, false)
   - If y is on: set_device(y, false)
4. After all adjustments, call ready() to confirm setup

## Cautions
- Historical data suggests a may be required for large meetings, but this is not definitively proven
- Device f and y should be turned off for large meetings based on observed patterns
- Always verify device states after each adjustment
- If initial state already matches target, call ready() immediately

Current observations and environment feedback always override this skill.