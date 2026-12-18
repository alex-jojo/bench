---
name: device-requirements-training-remote-presentation
description: |
  Configures devices for training sessions with remote attendance and presentation, reusing foundational base devices
---

### Device Requirements for Training with Remote Attendance and Presentation

**Purpose**  
Configures devices for training sessions involving remote attendees and presentations, reusing foundational devices for visibility and room status.

**When to Use**  
For training sessions (training = true) with remote attendees (remote_attendees = true) and presentations (presentation = true).

**Inputs / Expected Context**  
- Training session booking  
- Remote attendance confirmed (remote_attendees = true)  
- Presentation required (presentation = true)  

**Workflow**  
1. [reuse skill: base-devices-setup | when: base devices required | provides: visibility and room status]  
2. Enable **Video conferencing terminal (d)** for remote attendees.  
3. Enable **Projector (c)** for the presentation.  
4. Enable **Lectern amplification (e)** for the presentation.  
5. Enable **Shared whiteboard link (f)** for training sessions.  

**Verification**  
Confirm the on-list includes:  
- **Main lighting (a)** and **Door occupancy sign (b)** from the reused skill  
- **Video conferencing terminal (d)**, **Projector (c)**, **Lectern amplification (e)**, and **Shared whiteboard link (f)**  

**Constraints / Guardrails**  
- Cannot omit **Main lighting (a)** or **Door occupancy sign (b)** due to their always-required status.  
- **Breakout groups (breakout_groups)** are explicitly disabled (false), so no additional devices for group splitting are enabled.  

**Output**  
The room is configured with base devices for visibility and room status, plus specialized equipment for remote participation and presentations.
