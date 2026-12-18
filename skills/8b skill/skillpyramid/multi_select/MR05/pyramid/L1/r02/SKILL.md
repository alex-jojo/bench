---
name: large-group-with-presentation
description: |
  Ensures projector and foundational devices for large presentations
---

### Skill: Large Group with Presentation Requires Projector and Lighting

**Purpose**  
Provides equipment for large group presentations, including foundational devices and a projector.

**When to Use**  
When `large_meeting` is true and `presentation` is true.  

**Inputs / Expected Context**  
- `large_meeting` = true  
- `presentation` = true  
- No remote attendees or breakout groups  

**Workflow**  
1. [reuse skill: base-devices-setup | when: large_meeting=true and presentation=true | provides: a, b]  
2. Enable **Projector (c)** to support the presentation.  

**Verification**  
Confirm **Main lighting (a)**, **Door occupancy sign (b)**, and **Projector (c)** are enabled in the on-list before proceeding.  

**Constraints / Guardrails**  
- **Main lighting (a)** and **Door occupancy sign (b)** are always required (see `base-devices-setup`).  
- **Projector (c)** is required only when `large_meeting` and `presentation` are both true.  
- No attribute dependencies override the foundational devices (`a`, `b`).  

**Output**  
The room is equipped with **Main lighting (a)**, **Door occupancy sign (b)**, and **Projector (c)**, ensuring visibility, accessibility, and presentation support for large groups.
