---
name: multi-select-mr05-r19
description: |
  Skill: Training with Breakout Groups Requires Lectern Amplification
---

### Skill: Training with Breakout Groups Requires Lectern Amplification

**Rules:**  
- **Training** (true) and **breakout_groups** (true) require **e** (Lectern amplification) in addition to the base devices.  
- **Large_meeting** (false) and **remote_attendees** (false) do not override these requirements.  
- **Presentation** (false) and **large_meeting** (false) exclude devices like **c** (Projector) or **d** (Video conferencing terminal).  

**Evidence:**  
In trajectory **R19**, enabling **e** (Lectern amplification) after reusing the base devices led to a successful outcome (task_success: true). This device aligns with:  
- **e** (Lectern amplification): Supports training sessions with breakout groups.  

**Unresolved Alternatives:**  
- **f** (Shared whiteboard link) could be relevant for breakout groups, but it was not enabled in R19. This does not confirm or rule out its necessity in other cases.  
- **x** (Background music) or **y** (Decorative lights) are not tied to the attributes in this instance.  

**Workflow:**  
1. [reuse skill: base-devices-setup | when: training and breakout_groups | provides: Main lighting, Door occupancy sign]  
2. Enable **e** (Lectern amplification) to support training sessions with breakout groups.  

**Verification:**  
Confirm the base devices are reused and **e** is enabled in the on-list before proceeding.  

**Constraints / Guardrails:**  
- The base devices (**a**, **b**) are **always required** through the shared skill.  
- **e** (Lectern amplification) is specifically needed for training with breakout groups.  
- No attribute dependencies (e.g., `large_meeting`, `remote_attendees`) override these requirements.  

**Output:**  
The room is equipped with **Main lighting (a)**, **Door occupancy sign (b)**, and **Lectern amplification (e)**, ensuring visibility, room status indication, and audio support for training with breakout groups.
