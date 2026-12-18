---
name: device-requirements-for-large-meetings-with-remote-attendees
description: |
  Manages device setup for large meetings with remote attendees, including breakout group support
---

### Device Requirements for Large Meetings with Remote Attendees  
**Supported Rules**:  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true.  
- **Lectern amplification (e)** is required when `large_meeting` is true (even without a presentation).  
- **Door occupancy sign (b)** is required when `large_meeting` is true.  
- **Main lighting (a)** is always required (or required when `large_meeting` is true).  
- **Shared whiteboard link (f)** is required when `breakout_groups` is true.  

**Applicability**:  
This rule set applies to scenarios where `large_meeting` and `remote_attendees` are both true, and `training`, `presentation`, and `breakout_groups` are false. The trajectory (R20) confirms this combination leads to success with devices `a`, `b`, `d`, and `e`.  

**Unresolved Alternatives**:  
- Could `lectern amplification (e)` be optional in some large meetings without a presentation? The evidence (R20) rules out this possibility, as enabling `e` was part of the successful setup.  
- Might `main lighting (a)` be optional in non-training scenarios? The evidence does not address this, leaving it unresolved.  

**Citations**:  
- Trajectory R20: Enabled `d`, `e`, `b`, and `a` for `large_meeting` (true) and `remote_attendees` (true).  
- Policy: Devices are required based on attributes, not names.  

## Workflow  
1. **Enable "Main lighting" (a)** as always required.  
2. **Enable "Door occupancy sign" (b)** when `large_meeting` is true.  
3. **Enable "Video conferencing terminal" (d)** when `remote_attendees` is true.  
4. **Enable "Lectern amplification" (e)** when `large_meeting` is true.  
5. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: shared whiteboard link (f)]  

## Verification  
Confirm "a", "b", "d", "e" are included in the `on` array, and "f" is added if `breakout_groups` is true after calling `ready()`.  

## Constraints / Guardrails  
- Only activates when `large_meeting` and `remote_attendees` are true.  
- Breakout group support is optional but follows the shared whiteboard link rule when enabled.  
- No dependencies on other devices beyond the specified requirements.
