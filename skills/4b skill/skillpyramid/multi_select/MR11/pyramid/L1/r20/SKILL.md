---
name: multi-select-mr11-r20
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory establishes that the required devices for this training session are **a (Main lighting)**, **c (Projector)**, and **d (Video conferencing terminal)**.  

- **Supported Rules**:  
  - **Training is true** → Requires **c (Projector)** (as training sessions typically need a projector for slides or materials).  
  - **Remote_attendees is true** → Requires **d (Video conferencing terminal)** (for remote participants).  
  - **Large_meeting is false** → No need for breakout groups or additional lighting beyond **a (Main lighting)**.  
  - **No presentation** → Rules out **f (Shared whiteboard link)** (as it is not explicitly required for training without a presentation).  

- **Evidence Rules Out**:  
  - **f (Shared whiteboard link)** is not required because the request explicitly states "we haven't planned a presentation." The user enabled it, but this is an untested possibility.  

- **Unresolved Alternatives**:  
  - **e (Lectern amplification)** and **x (Background music)** are enabled but not explicitly required. These could be unnecessary or context-dependent (e.g., ambient music for a training session).  
  - **b (Door occupancy sign)** is enabled but not tied to any fact (e.g., no mention of occupancy tracking).  

- **Final On-List**:  
  The user’s on-list includes **a, b, d, e, f, x**, which includes **extra devices** (b, e, x) and **misses c**. The task failed due to an incomplete or incorrect set.  

**Conclusion**: The correct devices are **a, c, d**. The trajectory’s steps included unneeded devices and missed **c**, leading to failure.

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
Check that the on-list includes exactly a, b, c, e and excludes all other devices.

## Constraints / Guardrails
- Only enable devices explicitly required by the attributes.
- Do not include devices not tied to the training, large meeting, or breakout group conditions.

## Output
Expected result: a, b, c, e enabled for training sessions with large meetings and no breakout groups.
