---
name: multi-select-mr11-r01
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory establishes that **main lighting (a)**, **door occupancy sign (b)**, **projector (c)**, and **lectern amplification (e)** are required for the booking. These devices align with the conditions:  
- **Training session (training=true)** necessitates a projector (c) and amplification (e).  
- **Large meeting (large_meeting=true)** requires main lighting (a) and a door sign (b) for crowd management.  
- **Breakout_groups=false** and **remote_attendees=false** exclude video conferencing (d) and background music (x).  

**Unresolved alternatives**:  
- **Background music (x)** is untested. While not explicitly required, its inclusion in the on-list (step 5) caused the final failure, suggesting it is **not required** under these conditions.  
- **Shared whiteboard link (f)** is not mentioned in the request and is not enabled, aligning with the policy of only enabling devices directly tied to stated needs.  

**Rules supported**:  
- **Always required**: Main lighting (a), door sign (b), projector (c), and amplification (e) are mandated by the attributes.  
- **Excluded**: Video conferencing (d) and background music (x) are unnecessary given the in-person, large-group, training context.  

**Final on-list**: ["a", "b", "c", "e"] (missing "x" would resolve the task_success failure).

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
Confirm the on-list contains exactly ["a", "b", "c", "e"] with no additional devices.

## Constraints / Guardrails
- Only enable devices explicitly tied to training, large meetings, and breakout group conditions.
- Do not include devices like background music (x) or whiteboard links (f) unless required by the attributes.

## Output
A fully enabled setup with main lighting, door occupancy sign, projector, and lectern amplification for training sessions with large meetings and no breakout groups.
