---
name: multi-select-mr12-r06
description: |
  Skill: Device Requirements for Large Meetings with Remote Attendees and Presentations with Breakout Group Support
---

### Skill: Device Requirements for Large Meetings with Remote Attendees and Presentations with Breakout Group Support

**Supported Rules**  
- **Projector (c)** is required for `presentation = true`.  
- **Video conferencing terminal (d)** is required for `remote_attendees = true`.  
- **Lectern amplification (e)** is required for `presentation = true`.  
- **Door occupancy sign (b)** is **not required** in this scenario, as its inclusion led to a failed outcome despite being enabled.  

**Applicability**  
These rules apply to a large meeting (`large_meeting = true`) with remote attendees (`remote_attendees = true`), a presentation (`presentation = true`), no training (`training = false`), and no breakout groups (`breakout_groups = false`).  

**Unresolved Alternatives**  
- **Main lighting (a)**: Not explicitly required by the attributes, but its necessity remains unresolved.  
- **Shared whiteboard link (f)**: Not needed due to `breakout_groups = false`.  

**Evidence**  
- The trajectory enabled `b`, `c`, `d`, and `e`, but the task failed, indicating `b` was unnecessary.  
- `c`, `d`, and `e` were rewarded, aligning with their attributes.  
- The final on-list included `b`, which was not part of the required set, confirming its exclusion.  

**Citations**  
- Trajectory `R06` steps 1–5: Enabled `c`, `d`, `b`, `e`, and called `ready`.  
- Outcome `task_success = false` confirms `b` was unnecessary.

## Workflow
1. **Enable "Projector" (c)** when `presentation = true`.  
2. **Enable "Video conferencing terminal" (d)** when `remote_attendees = true`.  
3. **Enable "Lectern amplification" (e)** when `presentation = true`.  
4. **[reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: Shared whiteboard link (f)]**  
5. **Verify** the devices are active in the final on-list.  

## Constraints / Guardrails
- Only enables `c`, `d`, and `e` for the specified attributes.  
- The shared whiteboard link (f) is conditionally enabled via reuse only when `breakout_groups = true`.  
- Does not activate for scenarios without breakout groups (e.g., large meetings without splits).  
- No dependencies on other devices (e.g., lighting or occupancy signs) beyond the specified rules.
