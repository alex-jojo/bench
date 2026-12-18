---
name: multi-select-mr09-r15
description: |
  Provisional Skill: Device Requirements for Training with Breakout Groups (with large meeting foundational devices)
---

### Provisional Skill: Device Requirements for Training with Breakout Groups (with large meeting foundational devices)

**Purpose**  
Provision device requirements for training sessions with breakout groups, incorporating foundational infrastructure for large meetings.

**When to Use**  
- When `training = true` and `breakout_groups = true`  
- As a composite skill that reuses large meeting foundational devices when `large_meeting = true`

**Inputs / Expected Context**  
- `training = true`  
- `breakout_groups = true`  
- May include `large_meeting = true` (triggers foundational infrastructure)  
- `remote_attendees` and `presentation` attributes may influence additional requirements

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
   - Enables **Main lighting (a)** and **Door occupancy sign (b)** for large meetings  
2. If `breakout_groups = true`:  
   - Enable **Shared whiteboard link (f)** for collaborative breakout sessions  
3. If `training = true`:  
   - Enable **Lectern amplification (e)** for training sessions  
4. If `remote_attendees = true`:  
   - Enable **Video conferencing terminal (d)** for remote participation  
5. Avoid enabling **Projector (c)**, **Decorative lights (y)**, or **Background music (x)** unless explicitly required by other attributes  

**Verification**  
- Confirm `a` and `b` are enabled when `large_meeting = true`  
- Ensure `f` is enabled for `breakout_groups = true`  
- Validate `e` is enabled for `training = true`  
- Check `d` is only enabled when `remote_attendees = true`  

**Constraints / Guardrails**  
- Only applies when `training = true` and `breakout_groups = true`  
- Reuses `large-meeting-foundational-devices` for large meeting infrastructure without duplicating device enables  
- Does not enable non-essential devices (`c`, `y`, `x`) unless explicitly required  
- Maintains exclusive control over attribute-specific device enables (d, f, e)  
- Ensures no conflicts with base infrastructure from `large-meeting-foundational-devices`  

**Output**  
- `a` (Main lighting) and `b` (Door occupancy sign) enabled for large meetings  
- `f` (Shared whiteboard link) enabled for breakout groups  
- `e` (Lectern amplification) enabled for training  
- `d` (Video conferencing terminal) enabled for remote attendees
