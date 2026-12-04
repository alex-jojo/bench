---
name: multi-select-mr07-r14
description: |
  Provisional Skill: Breakout Group Setup Adjustments
---

### Provisional Skill: Breakout Group Setup Adjustments

**Observations for this instance (R14):**  
- **Booking attributes:** `presentation: true`, `remote_attendees: true`, `large_meeting: true`, `breakout_groups: true`.  
- **Initial on-devices:** `["a", "d", "y"]`.  
- **Actions taken:** Turned on `c`, `e`, `f`; turned off `y`. Final on-devices: `["a", "c", "d", "e", "f"]`.  
- **Outcome:** `task_success: false`.  

**Supported Rule:**  
When `breakout_groups: true`, certain devices must be adjusted beyond the initial state. The example shows that turning off `y` and enabling `c`, `e`, and `f` was insufficient for success. This suggests that additional devices or different configurations may be required for breakout groups, but the exact requirements are unresolved.  

**Untested Possibilities vs. Excluded Cases:**  
- **Excluded:** The initial state (`["a", "d", "y"]`) was incorrect, as it did not meet the target (since `y` was turned off).  
- **Untested:** Whether other devices (e.g., `b`, `g`, etc.) should be on/off for breakout groups. The current evidence does not confirm or rule out their role.  

**Limitations:**  
A single example cannot establish an "always" or "never" rule. Alternative explanations (e.g., missing devices, incorrect device assignments) remain plausible. Further data from similar bookings would be needed to refine this skill.
