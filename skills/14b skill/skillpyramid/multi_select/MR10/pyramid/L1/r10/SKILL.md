---
name: multi-select-mr10-r10
description: |
  Provisional Skill for Instance R10 with video conferencing reuse
---

### Provisional Skill for Instance R10 with video conferencing reuse

**Supported Rules**  
When `large_meeting` is true, `remote_attendees` is true, and `breakout_groups` is true, enable:  
- [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees=true | provides: device d enabled]  
- `a` (Main lighting) for visibility in large groups.  
- `b` (Door occupancy sign) to indicate room usage.  
- `f` (Shared whiteboard link) for breakout collaboration.  

**Observations**  
- The trajectory confirms success with these four devices enabled under the specified conditions (`large_meeting`, `remote_attendees`, `breakout_groups`).  
- No reward was given for enabling `c` (Projector) or `e` (Lectern amplification), implying they are not required here (consistent with `presentation=false` and no audio emphasis).  

**Unresolved Alternatives**  
- The policy does not clarify whether `a` (Main lighting) is always required or only for large meetings.  
- The role of `b` (Door occupancy sign) might depend on venue-specific rules not tested here.  
- `f` (Shared whiteboard link) could be optional if breakout groups use physical whiteboards instead.  

**Excluded Possibilities**  
- Devices not enabled (`c`, `e`, `x`, `y`) are ruled out for this case due to the absence of `presentation`, `training`, or decorative needs.  

**Citations**  
- Trajectory R10: Enabled `d`, `a`, `b`, `f` with `task_success=true`.  
- No reward for unneeded devices (`c`, `e`).

--- SKILL 2 ---
name: enable-video-conferencing-for-remote-attendees
description: Enable video conferencing terminal (d) when remote attendees are present

# Enable Video Conferencing for Remote Attendees

## Purpose
Enable device d (Video conferencing terminal) exactly when remote_attendees attribute is true

## When to Use
When the booking includes remote participants (remote_attendees = true)

## Inputs / Expected Context
Observation of remote_attendees = true in the request attributes

## Workflow
1. Enable device "d" using enable_device("d")

## Verification
Confirm device "d" appears in the final on-list when remote_attendees = true

## Constraints / Guardrails
- Only applicable when remote_attendees = true
- Does not consider other attributes (presentation, training, etc.)
- Must not be combined with other device rules in this atomic skill

## Output
Device "d" (Video conferencing terminal) enabled in the room setup
