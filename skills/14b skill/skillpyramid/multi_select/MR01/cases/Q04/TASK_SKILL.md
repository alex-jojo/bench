# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices (IDs a–y) based on attributes: breakout_groups, presentation, remote_attendees, training, large_meeting. Follow venue's fixed setup policy with exact device matching.

## Possible Strategies
1. Evaluate each device against the five meeting attributes using conditional rules from historical data
2. Enable devices in sequence based on attribute triggers (e.g., remote_attendees → video conferencing terminal)
3. Confirm readiness only when on-list matches required devices exactly

## Retrieved Lessons
- From device-configuration-logic: 
  - Use explicit attribute-device mappings, not name-based assumptions
  - Follow policy of exact device matches (no extra or missing devices)
- From meeting-device-configuration-policy: 
  - Evaluate device requirements through conditional attribute checks
  - Verify final on-list against required set for task success
- From multi-select-mr01-r17: 
  - Video conferencing terminal (d) required for remote_attendees
  - Shared whiteboard link (f) required for breakout_groups
  - Main lighting (a) and lectern amplification (e) often used with breakout_groups
- From multi-select-mr01-r01: 
  - Projector (c) required for presentation
  - Door occupancy sign (b) sometimes used with breakout_groups

## Execution Checklist
1. **Evaluate attributes**: 
   - presentation: true → enable projector (c)
   - remote_attendees: true → enable video conferencing terminal (d)
   - breakout_groups: true → enable shared whiteboard link (f)
2. **Conditional enablement**:
   - Enable main lighting (a) and lectern amplification (e) based on historical patterns with breakout_groups
   - Do not enable door occupancy sign (b) as large_meeting is false
3. **Confirm readiness**:
   - Enable each required device one at a time
   - Ensure on-list contains exactly [a, c, d, e, f]
   - Call ready() only when final on-list matches required devices

## Cautions
- Do not assume device requirements based on name matches (e.g., "projector" for presentation)
- Avoid enabling devices not required by current attribute combination (e.g., background music x)
- Follow venue's fixed setup policy strictly - exact matches only
- If task fails, check for missing or extra devices in on-list
- Device requirements may vary with different attribute combinations

Current observations and environment feedback always override this skill.