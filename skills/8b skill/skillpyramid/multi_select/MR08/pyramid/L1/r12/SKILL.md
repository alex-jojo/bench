---
name: multi-select-mr08-r12
description: |
  Provisional Skill: Device Requirements for Training Sessions with Remote Attendees and Presentations
---

### Provisional Skill: Device Requirements for Training Sessions with Remote Attendees and Presentations

**Supported Rules:**  
- **Video Conferencing Terminal (d):** Enabled via reuse of `video-conferencing-terminal-for-remote-attendees` when `remote_attendees = true`.  
- **Projector (c):** Required when `presentation` is true.  
- **Main Lighting (a):** Required when `training` is true.  
- **Lectern Amplification (e):** Required when `presentation` is true.  
- **Door Occupancy Sign (b):** Required when `remote_attendees` is true.  

**Applicability:**  
These rules apply to the specific scenario where the request includes a training session (`training = true`), remote attendees (`remote_attendees = true`), a presentation (`presentation = true`), a small group (`large_meeting = false`), and no breakout groups (`breakout_groups = false`). The devices enabled in the trajectory (`d`, `c`, `a`, `e`, `b`) align with these attributes.  

**Evidence Established:**  
- The successful final on-list confirms that these five devices are required for the recorded conditions.  
- Rewards for each valid `enable_device` call (steps 1–5) validate that these devices are necessary in this context.  

**Unresolved Alternatives:**  
- **Main Lighting (a):** While enabled here due to `training = true`, the policy allows for "always required" devices. Further testing is needed to determine if lighting is universally required or context-dependent (e.g., based on `training` or `presentation`).  
- **Shared Whiteboard Link (f):** Not enabled in this case, but its relevance depends on `breakout_groups` (false here). If `breakout_groups` were true, it might be required.  

**Excluded Possibilities:**  
- **Background Music (x) and Decorative Lights (y):** Not enabled, and the trajectory’s success rules out their necessity for this setup.  
- **Untested Scenarios:** Rules for devices like `f` (whiteboard) or `x` (music) remain untested under different attribute combinations (e.g., `breakout_groups = true`).  

**Citation:**  
Trajectory `R12` (steps 1–5) and the terminal outcome (`task_success = true`) establish the necessity of devices `d`, `c`, `a`, `e`, and `b` under the given attributes.

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: enables device d]  
2. Enable device `c` (Projector) when `presentation` is true.  
3. Enable device `a` (Main Lighting) when `training` is true.  
4. Enable device `e` (Lectern Amplification) when `presentation` is true.  
5. Enable device `b` (Door Occupancy Sign) when `remote_attendees` is true.  

## Verification
- Confirm device `d` is enabled via the reused skill when `remote_attendees` is true.  
- Verify devices `c`, `a`, `e`, and `b` are enabled based on their respective attributes.  
- Ensure no extraneous devices are enabled.  

## Constraints / Guardrails
- The video conferencing terminal rule only applies when `remote_attendees` is explicitly true.  
- Other device rules (e.g., for `training`, `presentation`) operate independently and are not overridden by this reuse.  
- This skill assumes the base policy of enabling devices only when their conditions are met.
