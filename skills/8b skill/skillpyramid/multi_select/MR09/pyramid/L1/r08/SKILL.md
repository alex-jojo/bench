---
name: device-requirements-training-presentation-remote
description: |
  Configures devices for training sessions with presentations and remote attendees, reusing foundational large-meeting infrastructure
---

### Skill: Device Requirements for Training Sessions with Presentations and Remote Attendees

**Supported Rules:**
- **Projector (c)** is required for **presentation** (true) and **training** (true).  
- **Video conferencing terminal (d)** is required for **remote_attendees** (true).  
- **Lectern amplification (e)** is required for **presentation** and **large_meeting** (true).  

**Excluded Devices:**
- **Shared whiteboard link (f)** and **Background music (x)** are **not required** for this setup. Enabling them resulted in **zero reward**, indicating they are **unnecessary** in this context.  

**Unresolved Alternatives:**
- **Breakout_groups** (false) may influence the need for collaborative tools (e.g., whiteboard), but this is not explicitly addressed in the policy.  

**Citations:**  
- Trajectory **R08** enabled **c, d, e** (rewarded) and **x, f** (unrewarded), confirming their necessity/unnecessity.  
- **Training** (true) and **presentation** (true) directly justify **c, e**, while **remote_attendees** (true) justifies **d**.  
- **Large_meeting** (true) triggers [reuse skill: large-meeting-foundational-devices], ensuring **a** (lighting) and **b** (door sign) are enabled as defaults.  

**Applicability:**  
This skill applies to **training sessions** with **presentations** and **remote attendees**, but **breakout_groups** or **decorative elements** (e.g., **y**) are not addressed.

## Purpose  
Configure devices for training sessions with presentations and remote attendees, reusing foundational large-meeting infrastructure.

## When to Use  
- When `training = true`  
- When `presentation = true`  
- When `remote_attendees = true`  
- As a superset of `large-meeting-foundational-devices` for extended configurations  

## Inputs / Expected Context  
- `training = true`  
- `presentation = true`  
- `remote_attendees = true`  
- `large_meeting = true` (to trigger [reuse skill: large-meeting-foundational-devices])  

## Workflow  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: foundational lighting and occupancy sign]  
2. Enable **Projector (c)** for presentation requirements.  
3. Enable **Video conferencing terminal (d)** for remote attendees.  
4. Enable **Lectern amplification (e)** for presentation and large_meeting needs.  
5. Do not enable **Shared whiteboard link (f)** or **Background music (x)**, as they yield zero reward.  

## Verification  
- Confirm `a` and `b` are enabled via the reuse skill.  
- Validate `c, d, e` are enabled based on `presentation`, `training`, and `remote_attendees` attributes.  
- Ensure no unnecessary devices (e.g., `f`, `x`) are included.  

## Constraints / Guardrails  
- Requires `large_meeting = true` to activate foundational devices.  
- Does not handle `breakout_groups` or decorative elements (e.g., `y`).  
- Overrides only explicitly required devices (`c, d, e`); preserves base skill constraints.  

## Output  
- `a` (Main lighting) and `b` (Door occupancy sign) enabled via reuse.  
- `c` (Projector), `d` (Video conferencing terminal), and `e` (Lectern amplification) enabled for training, presentation, and remote attendance.
