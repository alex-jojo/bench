---
name: device-requirements-for-large-meetings-with-presentations
description: |
  Enables core devices for large meetings with presentations, reusing shared whiteboard link for breakout groups
---

### Device Requirements for Large Meetings with Presentations

**Purpose**  
Enable essential devices for large meetings with presentations, including a reusable shared whiteboard link for breakout groups when needed.

**When to Use**  
When `large_meeting` is **true** and `presentation` is **true**, regardless of other attributes. The shared whiteboard link (f) is automatically reused when `breakout_groups` is **true**.

**Inputs / Expected Context**  
- `large_meeting` = true  
- `presentation` = true  
- `breakout_groups` = true (triggers reuse of shared whiteboard link)  

**Workflow**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: enable device f]  
2. Enable device a (Main lighting)  
3. Enable device b (Door occupancy sign)  
4. Enable device c (Projector)  
5. Enable device e (Lectern amplification)  
6. Call `ready()` to confirm all devices are active  

**Verification**  
Confirm "a", "b", "c", "e", and "f" are included in the `on` array after calling `ready()`.  

**Constraints / Guardrails**  
- Only activates for large meetings with presentations.  
- Relies on the shared whiteboard link skill for breakout group support.  
- Excludes device d (Video conferencing terminal) when `remote_attendees` = false.  

**Output**  
The complete device setup for large meetings with presentations, including shared whiteboard link for breakout groups when required.
