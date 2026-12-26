# Meeting Room Configuration for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions (training=true) by evaluating device requirements against booking attributes, ensuring exact matches per policy rules.

## Possible Strategies
1. **Attribute Evaluation**: Use the booking's attributes (training=true, others=false) to determine required devices via policy rules and reference material.
2. **Conditional Enablement**: Enable required devices one at a time, avoiding assumptions based on device names or attribute labels.
3. **Verification**: Confirm readiness only when the on-list matches the exact required devices identified by attribute evaluation.

## Retrieved Lessons
- **device-configuration-logic**: Use meeting attributes (training=true) to determine device requirements, avoiding assumptions about device necessity based on attribute names.
- **meeting-device-configuration-policy**: Apply conditional evaluation for device enablement, ensuring no extra devices are included and exact matches are confirmed.
- **multi-select-mr01-r14**: Door occupancy sign (b) and lectern amplification (e) are required for training sessions, even when other attributes like remote_attendees or breakout_groups are false.

## Execution Checklist
1. **Evaluate Attributes**: Confirm the booking has training=true, presentation=false, remote_attendees=false, large_meeting=false, breakout_groups=false.
2. **Identify Required Devices**:
   - **b (Door occupancy sign)**: Required for training sessions (per multi-select-mr01-r14).
   - **e (Lectern amplification)**: Required for training sessions (per multi-select-mr01-r14 and r16).
   - Exclude other devices (a, c, d, f, x, y) as they are not supported by evidence for this attribute combination.
3. **Enable Devices**:
   - Call `enable_device("b")` (Door occupancy sign).
   - Call `enable_device("e")` (Lectern amplification).
4. **Confirm Readiness**:
   - Call `ready()` only when the on-list contains exactly `["b", "e"]`.

## Cautions
- Do not assume device requirements based solely on attribute names (e.g., "training" does not automatically require "lectern amplification" without policy confirmation).
- Verify each device against up to two attributes as per policy rules.
- Task failure occurs if extra devices (e.g., a, c, d) are included or if required devices (b, e) are missing.

Current observations and environment feedback always override this skill.