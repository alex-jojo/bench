---
name: device-requirements-for-training-with-remote-attendees-and-large-groups
description: |
  Skill for enabling devices in training sessions with remote attendees, large groups, and breakout group support
---

### Skill: Device Requirements for Training with Remote Attendees and Large Groups with Breakout Group Support  
**Supported Rules:**  
1. **Video conferencing terminal (d)** is required when `remote_attendees` is true.  
2. **Lectern amplification (e)** is required when `training` and `large_meeting` are both true.  
3. **Main lighting (a)** is required for `training` sessions.  
4. **Door occupancy sign (b)** is required for `large_meeting` scenarios.  
5. **Shared whiteboard link (f)** is required when `breakout_groups` is true (via reuse).  

**Applicability:**  
- These rules apply to the recorded conditions: `training = true`, `large_meeting = true`, `remote_attendees = true`, `presentation = false`, and `breakout_groups = false`.  
- The trajectory confirms that enabling `d`, `e`, `a`, and `b` results in a successful setup (task_success = true).  

**Unresolved Alternatives:**  
- **Background music (x)** or **Decorative lights (y)**: Not evaluated; their relevance depends on unobserved attributes.  

**Evidence Cited:**  
- Trajectory R04: Enabled `d` (remote_attendees), `e` (training + large_meeting), `a` (training), and `b` (large_meeting).  
- Outcome: Successful final on-list with no errors.  

**Excluded Possibilities:**  
- **Projector (c)**: Not required here, as `presentation = false` and `breakout_groups = false` (no need for split-screen or additional displays).  
- **Breakout group devices**: Not applicable due to `breakout_groups = false`.  

## Workflow  
1. **Enable "Video conferencing terminal" (d)** when `remote_attendees` is true.  
2. **Enable "Lectern amplification" (e)** when `training` and `large_meeting` are both true.  
3. **Enable "Main lighting" (a)** for `training` sessions.  
4. **Enable "Door occupancy sign" (b)** for `large_meeting` scenarios.  
5. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: shared whiteboard link (f)]  

## Verification  
Confirm all required devices (`d`, `e`, `a`, `b`, and optionally `f` if `breakout_groups` is true) are included in the `on` array after calling `ready()`.  

## Constraints / Guardrails  
- Only activates when `breakout_groups` is true for the shared whiteboard link.  
- Does not apply to scenarios without breakout groups (e.g., large meetings without splits).  
- No dependencies on other devices (e.g., lighting or occupancy signs) beyond the specified rules.
