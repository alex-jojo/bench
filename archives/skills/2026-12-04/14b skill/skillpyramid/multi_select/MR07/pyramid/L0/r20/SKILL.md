---
name: multi-select-mr07-r20
description: |
  Provisional Skill for Room Setup (Instance R20)
---

### Provisional Skill for Room Setup (Instance R20)

**Supported Rules:**  
- **Devices `a`, `c`, and `e` must be turned on** when the booking includes **`presentation: true`**, **`training: true`**, and **`breakout_groups: true`**.  
- **Devices `b`, `d`, and `f` remain on** regardless of attributes (possibly baseline essentials).  
- **Devices `x` and `y` must be turned off** in this scenario, likely due to **`breakout_groups: true`** (implying reduced need for large-room infrastructure).  

**Applicability:**  
This configuration applies to bookings with **`presentation: true`**, **`remote_attendees: true`**, **`training: true`**, **`large_meeting: false`**, and **`breakout_groups: true`**. The evidence from trajectory R20 confirms that these conditions require the final on-list `[a, b, c, d, e, f]`.  

**Unresolved Alternatives:**  
- **Untested possibilities:** Whether `a`, `c`, or `e` are required for **`remote_attendees: true`** alone, or if `x`/`y` might be needed in other attribute combinations (e.g., `large_meeting: true`).  
- **Excluded cases:** The evidence rules out `x` and `y` being required here, but a single instance cannot confirm this as a universal rule.  

**Citations:**  
- Trajectory R20 confirms `x` and `y` were turned off (`on-list` after step 5: `[a, b, c, d, e, f]`).  
- Initial state `[b, d, f, x, y]` suggests baseline devices (`b`, `d`, `f`) were already on, but `x` and `y` were corrected.  

**Note:** This skill is provisional and applies only to the observed conditions. Further data is needed to generalize beyond this instance.
