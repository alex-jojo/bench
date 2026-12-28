---
name: multi-select-mr05-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required devices for the booking are **Main lighting (a)** and **Lectern amplification (e)**. The observations establish that **door occupancy sign (b)** and **projector (c)** are untested possibilities ruled out by the evidence, as the booking has no presentation, no remote attendees, and no indication of requiring a projector for breakout groups.  

**Supported Rules:**  
- **Main lighting (a)** is always required for any meeting, as per the fixed setup policy.  
- **Lectern amplification (e)** is required for in-person meetings, even without a presentation.  
- **Door occupancy sign (b)** and **projector (c)** are excluded because:  
  - **Remote attendees (false)** and **no presentation** negate the need for a projector.  
  - **No indication** of occupancy signage in the request.  

**Unresolved Alternatives:**  
- **Door occupancy sign (b)** might be required in some setups, but the evidence does not confirm this.  
- **Projector (c)** could be needed for breakout groups, but the absence of a presentation and remote attendees rules it out.  

**Trajectory Evidence:**  
- **R10, step 1-4:** Enabled `a`, `e`, `b`, `c` (extra devices).  
- **R10, step 5:** Called `ready` with `on = [a, b, c, e]`, resulting in **task_success = false** (extra devices).  

**Conclusion:**  
The correct on-list must include only `a` and `e`. The inclusion of `b` and `c` was unnecessary, as evidenced by the failed outcome.
