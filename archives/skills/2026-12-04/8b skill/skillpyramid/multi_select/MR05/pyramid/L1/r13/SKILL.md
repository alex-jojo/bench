---
name: multi-select-mr05-r13
description: |
  Provisional Skill: Device Configuration Based on Booking Attributes with Breakout Group Delegation
---

### Provisional Skill: Device Configuration Based on Booking Attributes

**Supported Rules:**  
1. **Training (true) → Devices `c` and `e` must be on.**  
   - Evidence: In R13, `training: true` coincided with `c` and `e` being turned on (steps 2 and 4). These devices were critical for the task success.  
   - Applicability: Valid for training sessions, regardless of other attributes.  

2. **[reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: breakout group device setup]**  
   - Delegates to the canonical breakout group configuration skill to ensure **a** and **b** are on, and **d** and **x** are off.  
   - This handles the core breakout group requirement independently of other attributes.  

3. **Presentation (true) → Device `a` must remain on.**  
   - Evidence: `presentation: true` in R13 retained `a` in the final on-list (step 6). Initial state already had `a` on, and it was not toggled off.  
   - Applicability: Valid for presentations, regardless of other attributes.  

**Unresolved Alternatives:**  
- **Device `d` and `y` behavior:** The initial state had `d` and `y` on, but they were turned off during setup. This suggests they are not required for the given attributes, but their dependency on other attributes (e.g., `large_meeting`) remains untested.  

**Excluded Possibilities:**  
- **`d` and `y` being required:** The episode’s success relied on turning them off, confirming they are not part of the target state for this booking configuration.  

**Caveats:**  
- This skill applies to the specific attributes and devices observed in R13. It does not generalize to all possible attribute combinations or device catalogs.  
- Future episodes with different attributes (e.g., `large_meeting: true`) may require additional rules for `d` and `y`.  

**Trajectory Reference:** R13 (steps 1–6, final `on` state: `["a", "b", "c", "e"]`).
