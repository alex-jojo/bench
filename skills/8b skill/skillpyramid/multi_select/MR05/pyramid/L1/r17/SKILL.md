---
name: device-requirements-training-remote-presentation
description: |
  Enables devices for training sessions with remote attendees, presentations, and breakout groups using foundational base devices
---

### Skill: Device Requirements for Training with Remote, Presentation, and Breakout Features

**Purpose**  
Adds scenario-specific devices to the foundational base setup for training sessions involving remote participants, presentations, and breakout groups.

**When to Use**  
When a booking is for a **training session** (`training = true`), with **remote attendees** (`remote_attendees = true`), a **presentation** (`presentation = true`), and **breakout groups** (`breakout_groups = true`).

**Inputs / Expected Context**  
- A valid meeting request with the specified attributes  
- The `base-devices-setup` skill already active  

**Workflow**  
1. [reuse skill: base-devices-setup | when: training = true, remote_attendees = true, presentation = true, breakout_groups = true | provides: main lighting, door occupancy sign]  
2. Enable **Projector (c)** for presentation visuals.  
3. Enable **Lectern amplification (e)** to support presentation audio.  
4. Enable **Video conferencing terminal (d)** to accommodate remote attendees.  
5. Enable **Shared whiteboard link (f)** to facilitate breakout group collaboration.  

**Verification**  
Confirm the on-list includes `c`, `e`, `d`, and `f` in addition to the base devices `a` and `b` provided by `base-devices-setup`.  

**Constraints / Guardrails**  
- Requires the foundational `base-devices-setup` skill to be active.  
- Excludes non-essential devices like `x` (background music) and `y` (decorative lights).  
- Applies only to the specific combination of attributes: `training = true`, `remote_attendees = true`, `presentation = true`, and `breakout_groups = true`.  

**Output**  
The room is equipped with **Main lighting (a)** and **Door occupancy sign (b)** via `base-devices-setup`, and scenario-specific devices (`c`, `e`, `d`, `f`), enabling a fully functional training environment with remote access, presentation support, and breakout capabilities.
