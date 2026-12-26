---
name: multi-select-mr06-r20
description: |
  Skill: Device Setup Based on Booking Attributes
---

### Skill: Device Setup Based on Booking Attributes  
**Rules:**  
1. **Presentation (true)** → Turn on device `a`.  
2. **Remote attendees (true)** → Turn on device `c`.  
3. **Training (true)** → Turn on device `e`.  
4. **Breakout groups (true) + Large meeting (false)** → Turn off devices `x` and `y`.  

**Observations:**  
- In the successful trajectory (ID: R20), devices `a`, `c`, and `e` were explicitly turned on to align with the booking attributes (`presentation`, `remote_attendees`, `training` being true).  
- Devices `x` and `y` (initially on) were turned off, consistent with the combination of `breakout_groups` (true) and `large_meeting` (false).  
- Devices `b`, `d`, and `f` (initially on) remained untouched, suggesting they are either default-on or not governed by the tested attributes.  

**Unresolved Alternatives:**  
- **Untested Possibility:** Could `b`, `d`, or `f` be governed by other attributes (e.g., `large_meeting`)? The evidence does not confirm or refute this.  
- **Excluded Possibility:** The policy does not require `x` and `y` to be on in this scenario, as they were explicitly turned off.  

**Applicability:**  
This skill applies to scenarios where `presentation`, `remote_attendees`, and `training` are true, and `breakout_groups` is true with `large_meeting` false. Other configurations may require additional rules.
