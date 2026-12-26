# Training Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions according to the venue's fixed setup policy, using historical patterns and attribute-based rules.

## Possible Strategies
1. Enable core devices (a, b) for all training sessions
2. Enable video conferencing terminal (d) when training is true, regardless of remote_attendees
3. Enable lectern amplification (e) for training sessions based on historical evidence
4. Verify final configuration with ready() after sequential device enablement

## Retrieved Lessons
- From multi-select-mr10-r08: Training sessions require video conferencing terminal (d) even without remote attendees
- From multi-select-mr10-r15: Training sessions consistently require main lighting (a) and door occupancy sign (b)
- From multi-select-mr10-r03: Lectern amplification (e) may be required for training sessions, as its absence caused task failure in historical data

## Execution Checklist
1. Enable device `a` (Main lighting) for all training sessions
2. Enable device `b` (Door occupancy sign) for training sessions
3. Enable device `d` (Video conferencing terminal) when `training=true` (regardless of remote_attendees)
4. Enable device `e` (Lectern amplification) based on historical patterns for training sessions
5. Confirm final configuration with ready() after all required devices are enabled

## Cautions
- Do not assume device requirements based on device names (e.g., video conferencing terminal may be required for training even without remote attendees)
- Verify against the fixed setup policy rather than common expectations
- Ensure no extra devices are enabled beyond what the policy requires
- Device `e` (lectern amplification) may be required for training sessions even without breakout groups or presentations

Current observations and environment feedback always override this skill.