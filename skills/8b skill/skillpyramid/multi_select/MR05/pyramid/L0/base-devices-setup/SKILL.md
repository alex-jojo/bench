---
name: base-devices-setup
description: |
  Enables foundational devices required for all meeting configurations
---

### Skill: Base Devices for Meeting Setup

**Purpose**  
Provides the foundational devices required for all meeting setups, ensuring visibility and room status indication.

**When to Use**  
Always required for any meeting, regardless of attributes like size, remote attendance, or breakout groups.

**Inputs / Expected Context**  
- Any meeting booking (training, presentation, or general)  
- No explicit exclusion of these devices in policy rules  

**Workflow**  
1. Enable **Main lighting (a)** to ensure visibility for all attendees.  
2. Enable **Door occupancy sign (b)** to indicate the room is in use.  

**Verification**  
Confirm both devices are enabled in the on-list before proceeding.  

**Constraints / Guardrails**  
- These devices are **always required** and cannot be excluded under any conditions.  
- No attribute dependencies (e.g., `large_meeting`, `remote_attendees`) override their necessity.  

**Output**  
The room is equipped with **Main lighting (a)** and **Door occupancy sign (b)**, ensuring basic functionality and accessibility.
