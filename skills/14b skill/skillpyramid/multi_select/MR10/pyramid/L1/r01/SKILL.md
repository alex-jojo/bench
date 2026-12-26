---
name: multi-select-mr10-r01
description: |
  Provisional Skill with Reused Video Conferencing Logic
---

### Provisional Skill with Reused Video Conferencing Logic

**Supported Rules:**
- **Video conferencing terminal (d)** is required when **remote_attendees** is true.  
  *Evidence*: This rule is now delegated to the shared atomic capability `enable-video-conferencing-for-remote-attendees`. The original episode confirmed `d` was enabled when `remote_attendees` was true.

**Unresolved Cases:**
- **Devices `a` (Main lighting) and `b` (Door occupancy sign)** were enabled in this case, but their inclusion is **not confirmed** as a rule.  
  *Observation*: `large_meeting` was true, and both `a` and `b` were enabled. However, this is the only episode observed, so no definitive link exists between `large_meeting` and these devices. Alternative explanations (e.g., venue-specific defaults) remain possible.

**Excluded Possibilities:**
- **Devices `c` (Projector), `e` (Lectern amplification), `f` (Shared whiteboard link), `x` (Background music), and `y` (Decorative lights)** were not enabled.  
  *Evidence*: The task had no presentation (`presentation` = false), no training (`training` = false), and no breakout groups (`breakout_groups` = false). These attributes may rule out other devices, but the policy explicitly warns against assuming device requirements based on names alone.

**Workflow**
1. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees=true | provides: enables device d]
2. Enable devices `a` (Main lighting) and `b` (Door occupancy sign) based on observed correlation with `large_meeting` (note: this is unconfirmed and requires further validation)

**Verification**
- Confirm device `d` appears in the final on-list when `remote_attendees` = true
- Verify devices `a` and `b` are enabled when `large_meeting` = true (subject to validation)

**Constraints / Guardrails**
- Only apply the video conferencing reuse when `remote_attendees` = true
- Treat `a` and `b` enablement as provisional until validated against additional episodes
- Do not assume other device requirements based on attribute names alone

**Output**
- Device `d` (Video conferencing terminal) enabled when required
- Devices `a` and `b` enabled based on observed correlation (pending validation)
