# Room Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a large meeting based on booking attributes and device catalog rules.

## Possible Strategies
1. Use the "large_meeting" attribute to determine required devices.
2. Check current device states against policy requirements.
3. Adjust devices using set_device() when necessary.

## Retrieved Lessons
- Devices required for large meetings should be on (from multi-select-mr07-r08).
- Avoid configuring devices not explicitly required by attributes (from multi-select-mr07-r18).

## Execution Checklist
1. Confirm "large_meeting" is true (current booking attribute).
2. Check device catalog for devices required by large meetings (a, b, d, e).
3. For each device:
   - If required by large_meeting and currently off → turn on.
   - If not required and currently on → turn off.
4. Call ready() when all devices match policy.

## Cautions
- Only adjust devices explicitly required by attributes.
- Do not assume device catalog rules beyond provided attributes.
- Current observations override policy recommendations.

Current observations and environment feedback always override this skill.