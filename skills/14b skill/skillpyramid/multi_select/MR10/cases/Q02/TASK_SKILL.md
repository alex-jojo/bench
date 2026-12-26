# Meeting Room Setup for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a presentation booking with no remote attendees, large meetings, or breakout groups.

## Possible Strategies
Based on retrieved skills and attribute analysis:
1. Enable core devices (a, b) required for all presentations
2. Avoid enabling devices for remote attendees (d) or large meetings (c)
3. Confirm readiness with ready() after enabling required devices

## Retrieved Lessons
- From multi-select-mr10-r04: Main lighting (a) and door occupancy sign (b) are required for presentations, even without large meetings or remote attendees
- From multi-select-mr10-r03: Projector (c) may not be required for presentations without specific attributes
- From multi-select-mr10-r02: Avoid enabling unnecessary devices like lectern amplification (e) or background music (x)

## Execution Checklist
1. Enable device `a` (Main lighting) - Required for all presentations
2. Enable device `b` (Door occupancy sign) - Required for all presentations
3. Do not enable device `c` (Projector) - No evidence of requirement without large meeting attribute
4. Do not enable device `d` (Video conferencing terminal) - Remote attendees attribute is false
5. Confirm readiness with `ready()` after enabling required devices

## Cautions
- Do not assume projector (c) is required just because it's named for presentations
- Avoid enabling devices like e (lectern amplification) or f (shared whiteboard) without explicit attribute triggers
- Only enable devices confirmed by historical records and policy analysis
- Ensure final on-list contains exactly the required devices (a and b) for this configuration

Current observations and environment feedback always override this skill.