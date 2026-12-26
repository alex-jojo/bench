# Meeting Room Setup Baseline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with no active flags (presentation, remote_attendees, training, large_meeting, breakout_groups all false)

## Possible Strategies
Based on historical data and policy constraints, when no attributes are active:
1. Avoid enabling devices based on attribute name assumptions
2. Follow explicit rules from successful episodes
3. Confirm readiness with minimal device configuration

## Retrieved Lessons
- From multi-select-mr08-r15: Main lighting (a) and door occupancy sign (b) are standard for all sessions, but this may not apply when no attributes are active
- From multi-select-mr08-r08: Video conferencing terminal (d) is only required when remote_attendees is true
- From multi-select-mr08-r13: No devices are required when all meeting attributes are false

## Execution Checklist
1. Check initial observation: all attributes are false
2. Identify baseline requirements:
   - No devices are explicitly required when all attributes are false
   - Avoid enabling devices based on attribute name assumptions
3. Confirm readiness with empty on-list

## Cautions
- Do not assume device requirements based on attribute names (e.g., "training" ≠ lectern amplification)
- Verify against explicit policy rules rather than intuitive assumptions
- Ensure no extra devices are enabled when no attributes are active
- A single episode cannot establish universal rules for device requirements

Current observations and environment feedback always override this skill.