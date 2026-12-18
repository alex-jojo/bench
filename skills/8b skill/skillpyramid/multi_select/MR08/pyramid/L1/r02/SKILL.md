---
name: multi-select-mr08-r02
description: |
  Skill: Device Enablement Rules for Meeting Setup with Reuse
---

### Skill: Device Enablement Rules for Meeting Setup with Reuse

**Supported Rules:**
1. **Video Conferencing Terminal (d)** is **never required** when `remote_attendees` is **false** (all in-person).  
   - *Evidence:* Enabling `d` when `remote_attendees` is false leads to failure, as confirmed by reward feedback (0 for enabling `d`).  
   - *Unresolved Alternative:* No valid alternative exists for this case, as the policy explicitly prohibits unnecessary device enablement.  

2. **Projector (c)** is **always required** for a presentation (`presentation` is **true**).  
   - *Evidence:* Enabled in the trajectory and confirmed as part of the final on-list.  

3. **Main Lighting (a)**, **Door Occupancy Sign (b)**, **Shared Whiteboard Link (f)**, and **Lectern Amplification (e)** are **required** when `large_meeting` is **true**.  
   - *Evidence:* These devices were enabled and included in the final on-list.  

**Unresolved Cases:**  
- **Breakout Groups (breakout_groups = true):** The trajectory enabled `f` (Shared Whiteboard Link), which may support breakout groups, but the policy does not explicitly link this to `breakout_groups`.  
- **Lectern Amplification (e):** Enabled despite no explicit mention of audio needs, but `presentation` being true may justify it.  

**Key Takeaway:**  
The trajectory demonstrates that enabling `d` (Video Conferencing Terminal) when `remote_attendees` is **false** leads to failure. This rules out its necessity in this scenario. Other devices align with the attributes, but `d` remains an untested edge case.

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: Video Conferencing Terminal (d)]  
2. Enable device `c` (Projector) when `presentation` is true.  
3. Enable devices `a`, `b`, `e`, and `f` when `large_meeting` is true.  
4. Ensure no other devices are enabled unless explicitly required by other attributes.  

## Verification
- Confirm device `d` is enabled in the on-list only when `remote_attendees` is true (via reuse).  
- Validate `c`, `a`, `b`, `e`, and `f` are enabled based on their respective attributes.  
- Ensure no unnecessary devices are enabled, as indicated by reward feedback.  

## Constraints / Guardrails
- The reuse for `d` only applies when `remote_attendees` is explicitly true.  
- Other device rules (e.g., `large_meeting`, `presentation`) remain independent and must be enforced separately.  
- Overrides are not allowed; all device enablements must follow their specific attribute-based rules.
