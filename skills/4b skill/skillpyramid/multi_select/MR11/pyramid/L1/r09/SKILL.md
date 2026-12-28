---
name: multi-select-mr11-r09
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that for a training session with a small group (large_meeting = false), remote attendees (remote_attendees = true), and a presentation (presentation = true), the required devices are **a (Main lighting)**, **c (Projector)**, **d (Video conferencing terminal)**, and **b (Door occupancy sign)**. The successful outcome confirms these four devices are necessary.  

- **Evidence for inclusion:**  
  - **Projector (c):** Required for a presentation (presentation = true).  
  - **Video conferencing terminal (d):** Needed for remote attendees (remote_attendees = true).  
  - **Main lighting (a):** Likely required for ambient lighting during a presentation.  
  - **Door occupancy sign (b):** Enabled in the trajectory, though not directly tied to attributes, but the successful outcome implies it is part of the fixed setup.  

- **Untested possibility:**  
  The door occupancy sign (b) is not explicitly required by the attributes (e.g., no mention of occupancy indicators in the policy or facts). However, the trajectory’s success suggests it is included in the fixed setup, leaving open whether it is always required or context-dependent.  

- **Alternative explanations:**  
  - The door sign (b) might be a fixed setup component regardless of the booking attributes.  
  - The lighting (a) could be required for general use, not strictly tied to the presentation.  

**Rules supported:**  
- Training sessions (training = true) require **projector (c)** and **video conferencing (d)**.  
- Remote attendees (remote_attendees = true) necessitate **video conferencing (d)**.  
- The fixed setup includes **door occupancy sign (b)**, even if not explicitly tied to attributes.  

**Unresolved case:** Whether **door occupancy sign (b)** is always required or context-dependent.

# Training with Small Group and Presentation Devices

## Purpose
Provides a reusable setup for training sessions with small groups, remote attendees, and presentations, ensuring essential devices are enabled based on the attributes.

## When to Use
When training is true, large_meeting is false, remote_attendees is true, and presentation is true.

## Inputs / Expected Context
- training: true
- large_meeting: false
- remote_attendees: true
- presentation: true

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
[reuse skill: multi-select-mr11-r09 | when: training=true and large_meeting=false and remote_attendees=true and presentation=true | provides: a, c, d, b]

## Verification
- Confirm that devices a, c, d, and b are enabled.
- Validate that the trajectory's successful outcome aligns with the enabled devices.

## Constraints / Guardrails
- The reuse of training-large-meeting-fixed-devices is only applicable when large_meeting is true, which is not the case in this scenario.
- The inclusion of video conferencing terminal (d) is explicitly tied to remote_attendees and presentation attributes.

## Output
Expected result: Devices a (Main lighting), c (Projector), d (Video conferencing terminal), and b (Door occupancy sign) are enabled for the training session with small group, remote attendees, and presentation.
