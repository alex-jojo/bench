---
name: multi-select-mr01-r13
description: |
  Skill: Device Setup for Large Meetings with Breakout Groups and Presentations
---

### Skill: Device Setup for Large Meetings with Breakout Groups and Presentations

**Supported Rules**  
For a large meeting (`large_meeting = true`), breakout groups (`breakout_groups = true`), and a presentation (`presentation = true`), the required devices are:  
- **Main lighting (a)**: Always required for visibility in large spaces.  
- **Door occupancy sign (b)**: Ensures attendees know the room is in use.  
- **Projector (c)**: Essential for presentations.  
- **Lectern amplification (e)**: Required for clear audio in large groups.  

**Excluded Devices**  
- **Video conferencing terminal (d)**: Not needed when `remote_attendees = false`.  
- **Background music (x)**: Unnecessary in this context; reward of 0 in the trajectory confirms it is not required.  

**Unresolved Alternatives**  
- **Shared whiteboard link (f)**: Not tested in this case. The evidence does not confirm or rule out its necessity for breakout groups.  

**Evidence**  
- The trajectory enabled `d` and `x`, which yielded no reward, indicating they were unnecessary.  
- The final on-list included `a`, `b`, `c`, `d`, `e`, `x`, but the task failed, confirming `d` and `x` were incorrect.  

**Applicability**  
This rule applies only to large meetings with breakout groups and presentations. Other scenarios (e.g., training sessions, remote attendees) may require different devices.  

**Trajectory Reference**  
- **Step 1–6**: Enabled `c`, `d`, `e`, `x`, `b`, `a` (partial correctness).  
- **Step 7**: `ready()` failed due to extra devices (`d`, `x`).  
- **Outcome**: `task_success = false` confirms incorrect inclusion of `d` and `x`.

## Workflow
[reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]  
Enable device 'b' (Door occupancy sign) to indicate room usage.  
Enable device 'c' (Projector) for presentation needs.  
Proceed with additional devices as required by specific attributes.  

## Verification
Confirm 'a' is present in the on-list before proceeding with other devices.  
Verify that 'b', 'c', and 'e' are enabled for the specified conditions.  

## Constraints / Guardrails
Mandatory inclusion of 'a' (Main lighting) with no exceptions.  
Cannot enable 'd' (Video conferencing terminal) or 'x' (Background music) when `remote_attendees = false`.  
Ensure 'f' (Shared whiteboard link) is only enabled if explicitly required for breakout groups.  

## Output
Basic lighting configuration for the room, along with necessary devices for large meetings with breakout groups and presentations.
