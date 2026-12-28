---
name: multi-select-mr11-r15
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Required Devices for Training with Large Group and Remote Attendees**  
- **Projector (c)**: Needed for the presentation.  
- **Video Conferencing Terminal (d)**: Required for remote attendees.  
- **Shared Whiteboard Link (f)**: Essential for the presentation.  
- **Main Lighting (a)**: Necessary for a large group.  
- **Lectern Amplification (e)**: Required for the presentation.  

**Unconfirmed Alternative**:  
- **Door Occupancy Sign (b)**: Not required based on the evidence, but untested in this case.  

**Evidence Rules Out**:  
- **Door Occupancy Sign (b)**: Not needed for a training session with a large group and remote attendees. The trajectory included it unnecessarily, leading to a failed outcome.  

**Supported Rules**:  
- **Training (true)**: Requires projector (c), whiteboard (f), and amplification (e).  
- **Large Meeting (true)**: Requires main lighting (a).  
- **Remote Attendees (true)**: Requires video conferencing terminal (d).  
- **Breakout Groups (false)**: No need for additional group-specific devices.  

**Unresolved Case**:  
- **Background Music (x)** and **Decorative Lights (y)**: Not explicitly required by the facts, but their inclusion or exclusion remains unresolved.  

**Trajectory ID**: R15  
**Observations**: Enabled devices included **b** (door sign), which was unnecessary, leading to a failed final check. The correct on-list should have excluded **b**.

# Training with Large Meeting and Remote Attendees

## Purpose
Provides a reusable setup for training sessions with large meetings and remote attendees, ensuring essential devices are enabled based on the given attributes.

## When to Use
When training is true, large_meeting is true, remote_attendees is true, and breakout_groups is false.

## Inputs / Expected Context
- training: true
- large_meeting: true
- remote_attendees: true
- breakout_groups: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
[reuse skill: remote-attendees-devices | when: remote_attendees=true | provides: d]
[reuse skill: presentation-devices | when: presentation=true | provides: f]

## Verification
- Confirm that all required devices (a, b, c, d, e, f) are enabled.
- Ensure no unnecessary devices (e.g., b) are included.

## Constraints / Guardrails
- Only enable devices explicitly required by the attributes.
- Do not include devices for breakout groups or unrelated tasks.

## Output
Expected result: All devices (a, b, c, d, e, f) enabled for a training session with a large group and remote attendees, with no unnecessary devices.
