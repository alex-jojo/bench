---
name: multi-select-mr11-r04
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory establishes that for a meeting with a **presentation** (true), **remote_attendees** (true), and **no training** (false), the required devices are **a (Main lighting)**, **b (Door occupancy sign)**, **c (Projector)**, and **d (Video conferencing terminal)**. These devices are enabled in the successful final on-list, confirming the room is ready.  

- **Supported rules**:  
  - **Projector (c)** is required for a **presentation** (true).  
  - **Video conferencing terminal (d)** is required for **remote_attendees** (true).  
  - **Main lighting (a)** is always on, consistent with the venue’s fixed setup policy.  
  - **Door occupancy sign (b)** is enabled, though its necessity is not explicitly tied to attributes, suggesting it is part of a fixed policy.  

- **Evidence rules out**:  
  - **Lectern amplification (e)** and **background music (x)** are not enabled, indicating they are not required for this booking.  

- **Unresolved alternatives**:  
  - The **door occupancy sign (b)** could be optional, as its inclusion is not explicitly tied to any attribute.  
  - **Background music (x)** might be required for a presentation, but its absence in the on-list suggests it is not needed here.  

- **Alternative explanations**:  
  - The fixed setup policy may include **a (Main lighting)** and **b (Door occupancy sign)** regardless of attributes.  
  - **Projector (c)** and **video conferencing terminal (d)** are explicitly tied to **presentation** and **remote_attendees**, respectively.  

**Trajectory ID**: R04  
**Observations**: Enabled devices `a, b, c, d` with a successful final on-list (`task_success: true`).

# Multi-Select MR11 R04

## Purpose
Provides a reusable setup for meetings with presentation, remote attendees, and no training, ensuring essential devices are enabled based on attributes.

## When to Use
When presentation is true, remote_attendees is true, and training is false.

## Inputs / Expected Context
- presentation: true
- remote_attendees: true
- training: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
[enable device: d | when: remote_attendees=true | provides: d]

## Verification
Check that the on-list contains devices a, b, c, d and that the final on-list matches the successful trajectory.

## Constraints / Guardrails
- Only enable devices a, b, c, d when the conditions (presentation, remote_attendees, training) match.
- Do not enable devices e or x unless explicitly required by the scenario.

## Output
Expected result: Devices a (Main lighting), b (Door occupancy sign), c (Projector), and d (Video conferencing terminal) are enabled, confirming the room is ready for the meeting.
