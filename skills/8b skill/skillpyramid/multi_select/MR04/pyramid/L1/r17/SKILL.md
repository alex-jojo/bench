---
name: multi-select-mr04-r17
description: |
  Skill: Device Enablement for Training with Remote Attendees and Breakout Groups (reusing main lighting)
---

### Skill: Device Enablement for Training with Remote Attendees and Breakout Groups

**Purpose**  
Manages device enablement for training sessions with remote attendees and breakout groups, reusing the universal main lighting requirement.

**When to Use**  
For training sessions (`training` is true) with remote attendees (`remote_attendees` is true) or breakout groups (`breakout_groups` is true).

**Inputs / Expected Context**  
- `training` flag  
- `remote_attendees` flag  
- `breakout_groups` flag  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: unconditional enablement | provides: baseline lighting]  
2. If `remote_attendees` is true:  
   - Enable Video Conferencing Terminal (d)  
   - Enable Door Occupancy Sign (b)  
3. If `breakout_groups` is true:  
   - Enable Shared Whiteboard Link (f)  
4. If `training` is true:  
   - Enable Lectern Amplification (e)  
5. Confirm all enabled devices via system status check.  

**Verification**  
- Main lighting (a) must be present via reuse reference.  
- Video Conferencing Terminal (d) and Door Occupancy Sign (b) must be enabled if `remote_attendees` is true.  
- Shared Whiteboard Link (f) must be enabled if `breakout_groups` is true.  
- Lectern Amplification (e) must be enabled if `training` is true.  

**Constraints / Guardrails**  
- Cannot operate without `training` being true.  
- `Decorative Lights (y)` is explicitly excluded (no reward).  
- Main lighting (a) is universally required and cannot be omitted.  

**Output**  
The on-list must include:  
- Main lighting (a) via reuse  
- Video Conferencing Terminal (d) if `remote_attendees` is true  
- Door Occupancy Sign (b) if `remote_attendees` is true  
- Shared Whiteboard Link (f) if `breakout_groups` is true  
- Lectern Amplification (e) if `training` is true
