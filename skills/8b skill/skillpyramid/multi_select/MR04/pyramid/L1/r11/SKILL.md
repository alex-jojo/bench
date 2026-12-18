---
name: device-requirements-large-meeting
description: |
  Determines device requirements for large meetings with presentations, reusing main lighting setup from a dedicated skill
---

### Skill: Device Requirements for Large Meetings with Presentations

**Purpose**  
Determines device requirements for large meetings with presentations, reusing main lighting setup from a dedicated skill.

**When to Use**  
For large meetings (`large_meeting = true`) with presentations (`presentation = true`) and no remote attendees (`remote_attendees = false`).

**Inputs / Expected Context**  
- `large_meeting` boolean  
- `presentation` boolean  
- `remote_attendees` boolean  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: meeting setup | provides: Main lighting (a)]  
2. If `large_meeting = true`, enable door occupancy sign (b).  
3. If `presentation = true`, enable projector (c) and lectern amplification (e).  
4. Confirm all enabled devices via system status check.  

**Verification**  
- Main lighting (a) must be present via reuse.  
- Door occupancy sign (b) enabled if `large_meeting = true`.  
- Projector (c) and lectern amplification (e) enabled if `presentation = true`.  
- No unnecessary devices (e.g., d, f, x) should be included.  

**Constraints / Guardrails**  
- Cannot omit main lighting (a) due to reuse dependency.  
- Only enables door occupancy sign (b) for large meetings.  
- Presentation-specific devices (c, e) require explicit `presentation = true`.  

**Output**  
On-list must include:  
- Main lighting (a) via reuse  
- Door occupancy sign (b) if `large_meeting = true`  
- Projector (c) and lectern amplification (e) if `presentation = true`
