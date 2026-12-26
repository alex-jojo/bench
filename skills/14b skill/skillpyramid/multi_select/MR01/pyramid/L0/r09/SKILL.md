---
name: multi-select-mr01-r09
description: |
  Provisional Skill for Instance R09
---

### Provisional Skill for Instance R09

**Supported Rules:**
- **Enable Main lighting (a)**: Required for any session (untested if optional for small groups).
- **Enable Projector (c)**: Required when `presentation` is true (observed reward +1 here).
- **Enable Video conferencing terminal (d)**: Required when `remote_attendees` is true (observed reward +1 here).
- **Enable Lectern amplification (e)**: Required when `training` is true (observed reward +1 here).

**Exclusions:**
- **Do not enable Door occupancy sign (b)**: Unnecessary for this case (no mention of occupancy tracking in the request; included here but caused failure).
- **Do not enable Background music (x)**: Unnecessary for a training session with a presentation (included here but caused failure).

**Unresolved Alternatives:**
- Whether **Main lighting (a)** is required for small groups (evidence only shows it was enabled here, but no explicit rule).
- Whether **Shared whiteboard link (f)** is required for training sessions (not tested in this episode).
- Whether **Decorative lights (y)** are ever required (untested).

**Observations:**
- The episode failed because **extra devices (b, x)** were enabled, violating the policy of exact matches. Correct devices (a, c, d, e) were enabled but **additional devices caused failure**.
- Rewards confirmed that **c, d, e** were required for this configuration (presentation, remote_attendees, training). **a** was enabled but its necessity is not definitively ruled in or out by this episode alone.

**Applicability:**
- Apply these rules when `presentation`, `remote_attendees`, and `training` are true, and `large_meeting`/`breakout_groups` are false.
