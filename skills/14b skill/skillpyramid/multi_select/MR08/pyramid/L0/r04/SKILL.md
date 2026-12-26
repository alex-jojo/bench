---
name: multi-select-mr08-r04
description: |
  Provisional Skill for Booking Device Configuration
---

### Provisional Skill for Booking Device Configuration

**Supported Rules:**  
- **Enable Main lighting (a)** when `large_meeting` is true (observed reward for enabling `a` in R04).  
- **Enable Door occupancy sign (b)** when `large_meeting` is true (reward for `b` in R04).  
- **Enable Projector (c)** when `presentation` is true (reward for `c` in R04).  
- **Enable Video conferencing terminal (d)** when `remote_attendees` is true (reward for `d` in R04).  
- **Enable Lectern amplification (e)** when `presentation` is true (reward for `e` in R04).  

**Excluded Possibilities:**  
- **Background music (x)** and **Decorative lights (y)** are not required in this scenario (no reward for enabling `x` or `y` in R04, and their inclusion caused task failure).  

**Unresolved Alternatives:**  
- Whether **Shared whiteboard link (f)** is required for `presentation` is untested in this case (not enabled in R04, but task failure may not confirm its necessity).  

**Applicability:**  
This rule applies to bookings with `large_meeting = true`, `remote_attendees = true`, `presentation = true`, and `breakout_groups = false`.  

**Citations:**  
- R04: Enabled `a`, `b`, `c`, `d`, `e` (rewards: 1 each); enabled `x`, `y` (no reward). Task failed due to extra devices (`x`, `y`) or missing requirements.  

**Note:** A single episode cannot confirm universal rules (e.g., "always enable `a`"), but the evidence here supports the inclusion of `a`, `b`, `c`, `d`, `e` and exclusion of `x`, `y` for this configuration.
