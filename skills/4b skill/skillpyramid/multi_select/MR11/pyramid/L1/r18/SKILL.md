---
name: multi-select-mr11-r18
description: |
  **Skill Output**
---

**Skill Output**  
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]

# Multi-Select MR11 R18

## Purpose
Enables devices based on training, large meeting, and breakout group attributes using a reusable fixed setup policy.

## When to Use
When training is true, large_meeting is true, and breakout_groups is false.

## Inputs / Expected Context
- training: true
- large_meeting: true
- breakout_groups: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]

**Evidence rules out**:  
- **Device `c` (Projector)** and **`f` (Shared whiteboard link)** are not enabled, as neither `presentation` nor `breakout_groups` are true.  
- **Devices `x` (Background music)` and `y` (Decorative lights)** are not required, as the request does not imply a need for ambient sound or aesthetics.  

**Unresolved alternative**:  
The inclusion of `e` (Lectern amplification) in the on-list, despite `presentation` being false, suggests a policy that may require amplification for large meetings regardless of presentation. This remains untested and could be due to alternative explanations (e.g., general meeting amplification needs).  

**Trajectory ID**: R18, steps 1–5.  
**Key observations**: Enabled `d`, `b`, `a`, `e` before calling `ready`, resulting in a successful task with exactly four devices.
