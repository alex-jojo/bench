---
name: multi-select-mr05-r18
description: |
  Skill: Device Requirements for Training with Presentation (No Remote Attendees) with Base Device Reuse
---

### Skill: Device Requirements for Training with Presentation (No Remote Attendees)

**Purpose**  
Provides device requirements for training sessions with presentations and no remote attendees, reusing foundational lighting and occupancy devices.

**When to Use**  
For **training sessions** with **presentations**, **small groups**, and **no remote attendees**. Requires **main lighting (a)** and **door occupancy sign (b)** as base devices.

**Inputs / Expected Context**  
- Training session (training = true)  
- Presentation planned (presentation = true)  
- No remote attendees (remote_attendees = false)  
- Small group (large_meeting = false)  

**Workflow**  
1. [reuse skill: base-devices-setup | when: training with presentation and no remote attendees | provides: main lighting and door sign]  
2. Enable **Lectern amplification (e)** for training sessions (training = true).  
3. Enable **Projector (c)** for presentations (presentation = true).  

**Verification**  
Confirm **main lighting (a)**, **door occupancy sign (b)**, **lectern amplification (e)**, and **projector (c)** are enabled in the on-list.  

**Constraints / Guardrails**  
- **Main lighting (a)** and **door occupancy sign (b)** are **always required** and cannot be excluded.  
- **Shared whiteboard link (f)** and **video conferencing terminal (d)** are **never required** when remote_attendees = false and breakout_groups = false.  
- **Projector (c)** is required for presentations, but no explicit policy links it to attributes.  

**Output**  
The room is equipped with **main lighting (a)**, **door occupancy sign (b)**, **lectern amplification (e)**, and **projector (c)**, ensuring visibility, room status, training audio, and presentation support.
