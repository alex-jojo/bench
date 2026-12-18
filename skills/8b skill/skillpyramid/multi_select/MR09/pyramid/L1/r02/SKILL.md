---
name: multi-select-mr09-r02
description: |
  Provisional Skill: Device Requirements for Small In-Person Meetings with Breakout Groups using foundational large meeting infrastructure
---

### Provisional Skill: Device Requirements for Small In-Person Meetings with Breakout Groups

**Purpose**  
Configure devices for small in-person meetings with breakout groups, leveraging foundational large meeting infrastructure.

**When to Use**  
- When `large_meeting = false`  
- When `remote_attendees = false`  
- When `training = false`  
- When `presentation = false`  
- When `breakout_groups = true`  

**Inputs / Expected Context**  
- `large_meeting = false`  
- `remote_attendees = false`  
- `training = false`  
- `presentation = false`  
- `breakout_groups = true`  

**Workflow**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
   - Enables `a` (Main lighting) and `b` (Door occupancy sign) through foundational large meeting setup.  
2. For small meetings with breakout groups:  
   - Ensure `a` and `b` are enabled via the foundational skill.  
   - Do not enable `c` (Projector) or `e` (Lectern amplification) as they are explicitly excluded.  
   - `f` (Shared whiteboard link) remains optional for breakout groups.  

**Verification**  
- Confirm `a` and `b` are enabled through the foundational skill.  
- Validate that `c` and `e` are excluded from the on-list.  

**Constraints / Guardrails**  
- Only applies to small in-person meetings with breakout groups.  
- Relies on `large-meeting-foundational-devices` for foundational lighting/sign requirements.  
- Does not override attribute-specific rules for remote attendees or presentations.  

**Output**  
- `a` (Main lighting) and `b` (Door occupancy sign) enabled via foundational infrastructure.  
- `c`, `e` excluded; `f` optional for breakout groups.
