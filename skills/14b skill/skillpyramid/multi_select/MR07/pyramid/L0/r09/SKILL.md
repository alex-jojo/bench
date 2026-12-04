---
name: multi-select-mr07-r09
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rule**:  
When `presentation` is **true** and `large_meeting` is **true**, devices **a, b, c, and e** should be **on**, while **d and x** should be **off**. This aligns with the observed steps in **trajectory R09**, where the final on-list `["a", "b", "c", "e"]` matched the target state after adjusting switches based on these attributes.

**Applicability**:  
This rule applies to bookings with `presentation: true` and `large_meeting: true`, as seen in the provided episode. The initial on-list included `d` and `x`, but they were explicitly turned off during the process, indicating they are not required under these conditions.

**Unresolved Alternatives**:  
- **Untested Possibilities**:  
  - Whether other attributes (e.g., `remote_attendees`, `training`, or `breakout_groups`) interact with this rule.  
  - Whether devices like `d` or `x` are required in other attribute combinations (e.g., `training: true` or `breakout_groups: true`).  

- **Evidence-Ruled-Out Cases**:  
  - Devices `d` and `x` are **not required** when `presentation: true` and `large_meeting: true` (as they were turned off in this episode).  
  - The initial state (`d` and `x` on) was corrected, suggesting these devices are **excluded** under the current setup policy for this attribute combination.

**Caveats**:  
- A single example cannot establish an **always** or **never** rule. This is a provisional observation from **trajectory R09**.  
- Alternative explanations (e.g., device-specific policies unrelated to attributes) remain possible but untested.  

**Reference**:  
Trajectory R09:  
- Booking: `presentation: true`, `large_meeting: true`  
- Final on-list: `["a", "b", "c", "e"]` (after turning off `d` and `x`).
