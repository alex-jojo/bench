---
name: multi-select-mr09-r20
description: |
  Device Selection for Large Meetings with Breakout Groups (reuses foundational lighting/sign setup)
---

### Device Selection for Large Meetings with Breakout Groups  
**Purpose**  
Configure devices for large meetings with breakout groups, reusing foundational lighting and occupancy infrastructure.

**When to Use**  
- When `large_meeting = true`  
- When `breakout_groups = true`  
- [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a,b]  

**Inputs / Expected Context**  
- `large_meeting = true`  
- `breakout_groups = true`  
- `remote_attendees = false` (in-person only)  

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a,b]  
2. Enable **Shared whiteboard link (f)** to support collaboration in breakout groups.  
3. Exclude **Video conferencing terminal (d)** as remote attendees are absent.  

**Verification**  
- Confirm `a` (Main lighting) and `b` (Door occupancy sign) are enabled via reuse.  
- Ensure `f` is enabled and no unnecessary devices (e.g., `d`) are included.  

**Constraints / Guardrails**  
- Only applies to in-person large meetings with breakout groups.  
- Overrides `large-meeting-foundational-devices` constraints when `breakout_groups = true`.  

**Output**  
- `a` (Main lighting), `b` (Door occupancy sign), and `f` (Shared whiteboard link) enabled.
