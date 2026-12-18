---
name: multi-select-mr09-r14
description: |
  Device Requirements for Large Meetings with Remote Attendees and Breakout Groups (reusing foundational setup)
---

### Device Requirements for Large Meetings with Remote Attendees and Breakout Groups

**Purpose**  
Provide device requirements for large meetings with remote attendees and breakout groups, building on the foundational large-meeting setup.

**When to Use**  
- When `large_meeting = true`  
- When `remote_attendees = true`  
- When `breakout_groups = true`  
- As an extension of the `large-meeting-foundational-devices` skill for additional configuration needs

**Inputs / Expected Context**  
- `large_meeting = true`  
- `remote_attendees = true`  
- `breakout_groups = true`  
- Implicit dependency on `large-meeting-foundational-devices` for core devices

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
2. Enable **Shared whiteboard link (f)** for `breakout_groups` (confirmed by step 1).  
3. Enable **Video conferencing terminal (d)** for `remote_attendees` (confirmed by step 2).  
4. Enable **Projector (c)** for `presentation` (confirmed by step 3).  
5. Do not enable **Lectern amplification (e)**, **Decorative lights (y)**, or **Background music (x)** unless explicitly required by other attributes.  

**Verification**  
- Confirm `a` and `b` are enabled via `large-meeting-foundational-devices`.  
- Ensure `f`, `d`, and `c` are enabled for their respective attributes.  
- Validate no unnecessary devices are included (reward system confirms correctness).  

**Constraints / Guardrails**  
- Requires `large_meeting = true` as a prerequisite.  
- Does not override or conflict with `large-meeting-foundational-devices` logic.  
- Additional attributes like `presentation` may trigger further device requirements.  

**Output**  
- `a` (Main lighting), `b` (Door occupancy sign) from `large-meeting-foundational-devices`.  
- `f` (Shared whiteboard link), `d` (Video conferencing terminal), and `c` (Projector) enabled for specific attributes.
