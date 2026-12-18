---
name: device-requirements-large-meeting
description: |
  Manages device setup for large meetings with remote attendees, presentations, and breakout groups by reusing main lighting enabling logic
---

### Skill: Device Requirements for Large Meetings with Remote Attendees, Presentations, and Breakout Groups

**Purpose**  
Configures room devices for large meetings with remote participation, presentations, and breakout groups, reusing main lighting activation logic.

**When to Use**  
When `large_meeting` is true, and any combination of `remote_attendees`, `presentation`, or `breakout_groups` attributes apply.

**Inputs / Expected Context**  
- `large_meeting` flag  
- `remote_attendees` flag  
- `presentation` flag  
- `breakout_groups` flag  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: large_meeting | provides: main lighting]  
2. If `remote_attendees` is true, enable video conferencing terminal (d)  
3. If `presentation` is true, enable projector (c) and lectern amplification (e)  
4. If `presentation` or `breakout_groups` is true, enable shared whiteboard link (f)  
5. If `large_meeting` is true, enable door occupancy sign (b)  

**Verification**  
- Main lighting (a) must be confirmed via the reused skill  
- Video conferencing terminal (d) enabled when `remote_attendees` is true  
- Projector (c) and lectern amplification (e) enabled for `presentation`  
- Shared whiteboard link (f) enabled for `presentation` or `breakout_groups`  
- Door occupancy sign (b) enabled for `large_meeting`  

**Constraints / Guardrails**  
- Main lighting (a) is always required through the reused skill  
- Cannot override or omit main lighting (a)  
- Other devices follow attribute-based conditional logic  
- Must ensure all devices are enabled in a single workflow  

**Output**  
The on-list must include:  
- Device a (Main lighting) via reused skill  
- Device d (Video conferencing terminal) if `remote_attendees` is true  
- Devices c and e (Projector, Lectern amplification) if `presentation` is true  
- Device f (Shared whiteboard link) if `presentation` or `breakout_groups` is true  
- Device b (Door occupancy sign) if `large_meeting` is true
