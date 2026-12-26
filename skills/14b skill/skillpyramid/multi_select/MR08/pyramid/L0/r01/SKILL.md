---
name: multi-select-mr08-r01
description: |
  Provisional Skill for Device Selection
---

### Provisional Skill for Device Selection

**Supported Rules:**
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in R01, reward +1 for enabling d).
- **Main lighting (a)** is required for `large_meeting` (enabled in R01, which had `large_meeting = true`).
- **Door occupancy sign (b)** is required when `large_meeting` is true (enabled in R01, reward +1).
- **Lectern amplification (e)** is required for `training` sessions (enabled in R01, which had `training = true`).

**Applicability:**
- These rules apply to the observed conditions in R01: `training = true`, `remote_attendees = true`, `large_meeting = true`, `presentation = false`, `breakout_groups = false`.
- The successful outcome confirms that enabling {a, b, d, e} satisfies the policy for this configuration.

**Unresolved Alternatives:**
- **Shared whiteboard link (f)** was not enabled in R01. Its exclusion cannot rule out potential requirements for `training` or `large_meeting` (e.g., if breakout groups were involved, but `breakout_groups = false` here).
- **Background music (x)** and **decorative lights (y)** were never enabled in this episode, but their absence does not confirm they are never required (e.g., they might be needed for non-training events or smaller groups).

**Caveats:**
- A single episode cannot establish universal rules (e.g., `main lighting` might also be required for non-large meetings).
- The policy may prioritize attributes not explicitly mentioned in the request (e.g., `door occupancy sign` might relate to safety rules, not just group size). 

**Reference:**  
Trajectory R01 confirmed {a, b, d, e} as required for `training`, `remote_attendees`, and `large_meeting`. Other scenarios (e.g., small meetings with training) remain untested.
