---
name: multi-select-mr03-r20
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**
- When `breakout_groups` is **true**, devices `x` and `y` should be **off**.  
  *Evidence:* In trajectory R20, `breakout_groups` was true, and `x`/`y` were explicitly turned off during the setup process. This aligns with the final on-list (`["a","b","c","d","f"]`) excluding `x` and `y`.

- Devices `a` and `c` should be **on** when `presentation` and `training` are both **true**.  
  *Evidence:* In R20, `presentation` and `training` were true, and `a`/`c` were turned on (initially off) to achieve the target state.

**Applicability:**  
These rules apply to bookings where `breakout_groups` is true (requiring `x`/`y` off) and where both `presentation` and `training` are true (requiring `a`/`c` on). The absence of `large_meeting` (false) may also contribute to `x`/`y` being off, but this is **untested** in this instance.

**Unresolved Alternatives:**  
- It is unclear whether `x`/`y` being off is primarily due to `breakout_groups` being true, `large_meeting` being false, or a combination of both.  
- The role of `remote_attendees` (true in R20) in determining device states is **not addressed** in this example.  
- No evidence is provided to confirm whether `a`/`c` are required for `presentation` alone, `training` alone, or their combination.

**Caveats:**  
A single example cannot establish universal rules (e.g., "always on" or "never on"). These observations are provisional and should be validated against additional bookings with varying attribute combinations.
