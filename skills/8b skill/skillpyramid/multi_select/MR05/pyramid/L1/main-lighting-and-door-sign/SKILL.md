---
name: main-lighting-and-door-sign
description: |
  Enables essential base devices for all meeting configurations by reusing standardized setup
---

### Skill: Base Devices for Meeting Setup

**Purpose**  
Provides the foundational devices required for all meeting setups by reusing a standardized base configuration, ensuring visibility and room status indication.

**When to Use**  
Always required for any meeting, regardless of attributes like size, remote attendance, or breakout groups.

**Inputs / Expected Context**  
- Any meeting booking (training, presentation, or general)  
- No explicit exclusion of these devices in policy rules  

**Workflow**  
1. [reuse skill: base-devices-setup | when: meeting booking | provides: base devices setup]  
2. Confirm **Main lighting (a)** and **Door occupancy sign (b)** are enabled in the on-list to ensure basic functionality and accessibility.  

**Verification**  
Confirm both devices are enabled in the on-list before proceeding.  

**Constraints / Guardrails**  
- These devices are **always required** and cannot be excluded under any conditions.  
- No attribute dependencies (e.g., `large_meeting`, `remote_attendees`) override their necessity.  
- Relies on the `base-devices-setup` skill to handle the foundational device configuration.  

**Output**  
The room is equipped with **Main lighting (a)** and **Door occupancy sign (b)** via standardized setup, ensuring basic functionality and accessibility.
