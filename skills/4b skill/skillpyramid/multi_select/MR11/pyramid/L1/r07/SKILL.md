---
name: multi-select-mr11-r07
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory confirms that the required devices for this booking are **a (Main lighting)**, **b (Door occupancy sign)**, and **f (Shared whiteboard link)**.  

**Supported Rules**:  
- **Large meeting (true)**: Main lighting (a) is enabled, aligning with the need for adequate illumination in a large group setting.  
- **Breakout groups (true)**: Shared whiteboard link (f) is enabled, supporting collaborative work across smaller groups.  
- **Door occupancy sign (b)**: Enabled as part of a fixed setup policy, likely to indicate room availability.  

**Evidence Rules Out**:  
- **Projector (c)**: Not required, as no presentation is planned (presentation is false).  
- **Video conferencing terminal (d)**: Unneeded, as all attendees are in person (remote_attendees is false).  
- **Lectern amplification (e)**: Not required, as no mention of amplification or speeches is made.  
- **Background music (x)** and **Decorative lights (y)**: Not required, as no evidence links them to the attributes.  

**Unresolved Alternatives**:  
- The **door occupancy sign (b)** may be part of a fixed setup policy, but its inclusion here is not strictly derivable from the attributes.  
- **Shared whiteboard link (f)** could be required for breakout groups, but the trajectory does not explicitly tie this to the attributes, leaving room for alternative explanations (e.g., shared resources for all groups).  

**Trajectory ID**: R07  
**Observations**: Steps 1–3 enabled devices **a, b, f**, and the final `ready()` call confirmed success with these devices.

# Training with Large Meeting Fixed Devices

## Purpose
Provides a reusable setup for training sessions with large meetings, ensuring essential devices are always enabled.

## When to Use
When training is true, large_meeting is true, and breakout_groups is false.

## Inputs / Expected Context
- training: true
- large_meeting: true
- breakout_groups: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]

## Verification
<how to confirm progress or completion>

## Constraints / Guardrails
<limits, failure modes, and unsupported assumptions>

## Output
<expected result or capability provided>
