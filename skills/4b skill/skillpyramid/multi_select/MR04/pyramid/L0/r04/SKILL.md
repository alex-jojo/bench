---
name: multi-select-mr04-r04
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When **training** is true, **large_meeting** is true, and **breakout_groups** is true, the following devices must be **on**: `a`, `b`, `d`, `e`, `f`. The device `y` must be **off**.  

**Supported Rules:**  
- **Training** (true) and **breakout_groups** (true) require devices `a`, `b`, `d` to be on.  
- **Training** (true) and **large_meeting** (true) require devices `e`, `f` to be on.  
- **Presentation** (false) and **remote_attendees** (false) rule out the need for devices tied to presentations or remote access.  

**Evidence:**  
- The trajectory confirms that turning `a`, `b`, `d` on and `y` off aligns with the final on-list `["a", "b", "d", "e", "f"]` after the `ready()` call.  
- The initial on-list `["e", "f", "y"]` is adjusted by turning `y` off and adding `a`, `b`, `d`, consistent with the booking attributes.  

**Unresolved Alternatives:**  
- The device `y` could theoretically be required by **presentation** or **remote_attendees**, but these attributes are false, so this possibility is **ruled out** by the booking conditions.  
- The policy allows devices to be required by up to two attributes, but no other device in the trajectory contradicts the observed on/off states.  

**Conclusion:**  
The policy is satisfied by turning on `a`, `b`, `d`, `e`, `f` and off `y` under the given booking attributes. No further steps are needed.
