---
name: multi-select-mr10-r16
description: |
  Provisional Skill for Instance R16 with Reused Video Conferencing Rule
---

### Provisional Skill for Instance R16

**Supported Rules:**  
- **Enable Main lighting (a)**: Required for all bookings (rewarded in step 2).  
- **Enable Door occupancy sign (b)**: Required for training sessions (rewarded in step 4).  
- **Enable Projector (c)**: Required for presentations (rewarded in step 7).  
- [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees is true | provides: Enable Video conferencing terminal (d)]  
- **Enable Lectern amplification (e)**: Required for training sessions (rewarded in step 5).  
- **Enable Shared whiteboard link (f)**: Required for training sessions (rewarded in step 3).  

**Excluded Device:**  
- **Decorative lights (y)**: Unnecessary in this context (enabled in step 1 with 0 reward, leading to failure).  

**Unresolved Alternatives:**  
- The policy does not explicitly confirm whether **Door occupancy sign (b)** is required for small groups or only for large meetings. However, its inclusion was rewarded here, suggesting it is generally required for training.  
- The failure in this episode was caused by including **y**, which was not required. This confirms that **y** is not part of the correct set under these conditions.  

**Observations from Trajectory R16:**  
- Enabled devices `a`, `b`, `c`, `d`, `e`, `f` were rewarded (except `y`), but the task failed due to the inclusion of `y`.  
- The correct set likely excludes `y` and includes all others.  

**Applicability:**  
This rule applies to training sessions with presentations, remote attendees, and no breakout groups. Alternative explanations (e.g., `b` being optional for small groups) remain unresolved but are not contradicted by the evidence.
