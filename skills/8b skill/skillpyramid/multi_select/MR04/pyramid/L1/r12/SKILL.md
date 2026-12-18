---
name: device-requirements-large-meeting
description: |
  Ensures device requirements for large meetings with presentation and breakout groups
---

### Skill: Device Requirements for Large Meetings with Presentation and Breakout Groups

**Purpose**  
Guarantees essential devices are enabled for large meetings involving presentations and breakout groups, while excluding unnecessary equipment.

**When to Use**  
When organizing a large meeting that includes presentations and breakout groups, ensuring visibility and collaboration tools are activated.

**Inputs / Expected Context**  
- `large_meeting = true`  
- `presentation = true`  
- `breakout_groups = true`  
- `remote_attendees = false`  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: large meeting | provides: main lighting]  
2. Enable device `c` (Projector) for presentations.  
3. Enable device `f` (Shared Whiteboard Link) for breakout groups.  
4. Enable device `e` (Lectern Amplification) for presentations.  
5. Verify all required devices are in the on-list and exclude unnecessary ones.  

**Verification**  
- Main lighting (a) must be confirmed via the referenced skill.  
- Projector (c), Shared Whiteboard Link (f), and Lectern Amplification (e) must be in the on-list.  
- Video conferencing terminal (d), Decorative Lights (y), and Door Occupancy Sign (b) must be excluded.  

**Constraints / Guardrails**  
- Main lighting is now handled by the `main-lighting-enabling` skill and cannot be omitted.  
- Other devices depend on specific attributes (e.g., `presentation`, `breakout_groups`).  
- Devices like `d`, `y`, and `b` remain context-dependent and require explicit justification.  

**Output**  
The on-list must include devices `c`, `f`, and `e`, with `a` confirmed via the referenced skill, and exclude `d`, `y`, and `b`.
