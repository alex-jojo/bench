# Meeting Room Configuration Policy for Training Sessions with Large Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with large groups (training: true, large_meeting: true) by evaluating device requirements against meeting attributes.

## Possible Strategies
1. Parse current booking attributes (training, large_meeting, remote_attendees, breakout_groups)
2. Map attributes to required devices using conditional logic from retrieved skills
3. Enable each required device once
4. Confirm room readiness with ready() call

## Retrieved Lessons
- **device-configuration-logic** provides framework for mapping meeting attributes to device requirements.
- **meeting-device-configuration-policy** offers procedural schema for conditional device evaluation.
- **multi-select-mr01-r05** confirms Main Lighting (a), Door Occupancy Sign (b), and Lectern Amplification (e) are required for large meetings with training.
- **multi-select-mr01-r16** indicates Door Occupancy Sign (b) and Lectern Amplification (e) are required for training sessions with large groups.

## Execution Checklist
1. **Assess meeting attributes**:
   - training: true
   - large_meeting: true
   - remote_attendees: false
   - breakout_groups: false

2. **Evaluate device requirements**:
   - **Main Lighting (a)**: Required for large_meeting: true (based on r05).
   - **Door Occupancy Sign (b)**: Required for large_meeting: true (based on r05 and r16).
   - **Lectern Amplification (e)**: Required for training: true (based on r05, r16, and r14).

3. **Enable required devices**:
   - enable_device("a") for Main Lighting
   - enable_device("b") for Door Occupancy Sign
   - enable_device("e") for Lectern Amplification

4. **Confirm readiness**:
   - Call ready() only when the on-list contains exactly ["a", "b", "e"].

## Cautions
- Do not assume device requirements based solely on device names.
- Must follow fixed setup policy even if it contradicts intuitive expectations.
- Each device must be evaluated independently against up to two attributes.
- Avoid enabling devices not required by the current attribute combination.
- Ensure the final on-list matches the exact required devices for the attributes.

Current observations and environment feedback always override this skill.