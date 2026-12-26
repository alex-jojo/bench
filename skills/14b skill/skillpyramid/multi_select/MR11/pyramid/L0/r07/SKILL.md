---
name: multi-select-mr11-r07
description: |
  Provisional Skill for Instance R07
---

### Provisional Skill for Instance R07

**Supported Rules and Observations:**
- **Shared whiteboard link (f)** is required when **breakout_groups** is true. This is supported by the trajectory where `breakout_groups=true` and device `f` was enabled and contributed to task success.
- **Door occupancy sign (b)** is required when **large_meeting** is true. The trajectory included `large_meeting=true` and device `b` was enabled as part of the successful configuration.
- **Main lighting (a)** was enabled in this case but its requirement is unresolved. It may be tied to `large_meeting` or `breakout_groups`, but this cannot be confirmed from a single example.

**Unresolved Alternatives:**
- The role of **main lighting (a)** remains untested. While enabled here, its necessity might depend on other unobserved factors (e.g., time of day, venue policy).
- No evidence rules out **other devices** (e.g., `c`, `d`, `e`, `x`, `y`) in this scenario. Their exclusion is not justified by the current data.

**Applicability:**
- This skill applies to bookings with `breakout_groups=true` and `large_meeting=true`, but cannot generalize to other attribute combinations. A single example does not establish universal rules.
