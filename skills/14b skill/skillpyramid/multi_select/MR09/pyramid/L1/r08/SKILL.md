---
name: multi-select-mr09-r08
description: |
  Provisional Skill for Device Configuration
---

### Provisional Skill for Device Configuration

**Supported Rules Based on Observations (Trajectory R08):**
1. **Projector (c)** is required when `presentation=true` (reward +1 for enabling).
3. **Lectern amplification (e)** is required for `training=true` (reward +1 for enabling).
4. **Main lighting (a)** is likely required for `large_meeting=true` (reward +1 for enabling).
5. **Door occupancy sign (b)** may be required for `large_meeting=true` (reward +1 for enabling).

**Excluded Devices (Evidence Rules Out):**
- **Background music (x)** is not required in this context (reward 0 for enabling).
- **Shared whiteboard link (f)** is not required for this configuration (reward 0 for enabling).

**Unresolved Alternatives (Need Further Testing):**
- The necessity of **door occupancy sign (b)** and **main lighting (a)** for `large_meeting=true` remains ambiguous. While both were enabled and rewarded, their inclusion might depend on other untested factors (e.g., venue-specific policies).
- The policy does not explicitly link `training=true` to `lectern amplification (e)` or `projector (c)`, but the reward suggests a correlation.

**Key Takeaway:**  
The episode confirms that `presentation`, `remote_attendees`, `training`, and `large_meeting` attributes directly influence device requirements. However, the evidence does not support universal rules (e.g., "always enable lighting for large groups"). Further testing is needed to validate edge cases and attribute overlaps.

[reuse skill: enable-video-conferencing-when-remote | when: remote_attendees=true | provides: enable device d]
