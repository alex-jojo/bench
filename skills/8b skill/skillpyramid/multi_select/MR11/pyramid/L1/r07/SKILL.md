---
name: multi-select-mr11-r07
description: |
  Provisional Skill: Large Meeting with Breakout Groups using device enablement rules
---

### Provisional Skill: Large Meeting with Breakout Groups

**Purpose**  
Configures room devices for large in-person meetings with breakout groups using attribute-based device activation.

**When to Use**  
- When the meeting is described as large (`large_meeting = true`)  
- When breakout groups are planned (`breakout_groups = true`)  
- When all attendees are in-person (`remote_attendees = false`)  

**Inputs / Expected Context**  
- Boolean attributes: `large_meeting`, `breakout_groups`, `remote_attendees`  
- No additional context required beyond attribute values  

**Workflow**  
1. [reuse skill: device-enablement-by-attribute | when: large_meeting = true and breakout_groups = true | provides: enables main lighting, door occupancy sign, and shared whiteboard link]  
2. Confirm room readiness with `ready()`  

**Verification**  
- Confirm devices `a` (Main lighting), `b` (Door occupancy sign), and `f` (Shared whiteboard link) are enabled when `large_meeting = true` and `breakout_groups = true`  
- Ensure no extraneous devices are activated  

**Constraints / Guardrails**  
- Requires explicit attribute values for `large_meeting` and `breakout_groups`  
- Does not handle remote attendees (`remote_attendees = true`) or presentations  
- Fails if attributes are undefined or conflicting  

**Output**  
- A room configuration with `a`, `b`, and `f` enabled for large meetings with breakout groups
