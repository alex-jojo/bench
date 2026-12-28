---
name: multi-select-mr11-r12
description: |
  **Provisional Skill: Required Devices for Training with Large Group and Breakout Sessions**
---

**Provisional Skill: Required Devices for Training with Large Group and Breakout Sessions**  
**Supported Rules:**  
- **Training (true):** A shared whiteboard link (**f**) is required for collaborative note-taking during training.  
- **Large Meeting (true):** Main lighting (**a**) is necessary for visibility in a large in-person space.  
- **Breakout Groups (true):** A door occupancy sign (**b**) is needed to indicate room availability during group splits.  

**Evidence for Inclusion:**  
- The trajectory enabled **a**, **b**, and **f**, and the task succeeded, confirming these devices are required for the conditions (training, large group, breakout groups).  
- **f** aligns with training needs, while **a** and **b** are standard for large in-person events.  

**Evidence for Exclusion:**  
- **Projector (c)**, **video conferencing terminal (d)**, **lectern amplification (e)**, **background music (x)**, and **decorative lights (y)** are not enabled, consistent with no presentation (false) and all in-person attendance (remote_attendees: false).  

**Unresolved Alternatives:**  
- **Door occupancy sign (b)** might be optional in some setups, but its inclusion here is supported by the trajectory.  
- **Shared whiteboard link (f)** could theoretically be replaced by physical whiteboards, but the catalog specifies **f** as the required link.  

**Applicability:**  
This skill applies to training sessions with large groups requiring breakout sessions, no presentations, and all in-person attendance.

# Training with Large Group and Breakout Sessions

## Purpose
Provides a reusable setup for training sessions with large groups requiring breakout sessions, ensuring essential devices are always enabled.

## When to Use
When training is true, large_meeting is true, and breakout_groups is true.

## Inputs / Expected Context
- training: true
- large_meeting: true
- breakout_groups: true

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]

## Verification
Check that devices a, b, c, e are enabled and that f is included based on training requirements.

## Constraints / Guardrails
- Only enable devices specified in the reuse reference.
- Ensure no conflicting devices are enabled when conditions change.

## Output
Enabled devices a (Main lighting), b (Door occupancy sign), c (Projector), e (Lectern amplification), and f (Shared whiteboard link) for training with large groups and breakout sessions.
