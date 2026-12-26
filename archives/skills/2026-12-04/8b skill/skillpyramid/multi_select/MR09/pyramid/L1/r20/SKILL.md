---
name: multi-select-mr09-r20
description: |
  Skill: Room Setup Policy for Training and Presentation with Breakout Group Handling
---

### Skill: Room Setup Policy for Training and Presentation with Breakout Group Handling

**Supported Rules:**
1. **Device 'a' is required when `presentation` is true.**  
   - In trajectory R20, `presentation` was true, and device 'a' was turned on (initially off) to match the target state. This aligns with the rule.  
   - **Evidence:** Step 1 (reward 1) confirms 'a' was corrected from off to on.

2. **Device 'c' is required when `training` is true.**  
   - In R20, `training` was true, and device 'c' was turned on (initially off) to match the target state.  
   - **Evidence:** Step 2 (reward 1) confirms 'c' was corrected from off to on.

3. **Devices 'b', 'd', and 'f' are always required (on) regardless of attributes.**  
   - These devices were already on in the initial state and remained on in the final target state.  
   - **Evidence:** Initial and final on-lists include 'b', 'd', 'f' without changes.

4. **Devices 'x' and 'y' are turned off when `training` is true.**  
   - In R20, `training` was true, and both 'x' and 'y' were turned off (initially on) to match the target state.  
   - **Evidence:** Steps 3 and 4 (rewards 1) confirm 'x' and 'y' were corrected from on to off.

**Unresolved Alternatives:**  
- **Device 'x' and 'y' could also depend on `breakout_groups` or `remote_attendees`.**  
  - While `breakout_groups` was true in R20, the evidence does not explicitly link 'x'/'y' to this attribute. Similarly, `remote_attendees` being true could influence their state, but this is not confirmed.  
  - **Excluded Possibility:** The evidence rules out 'x'/'y' being required when `large_meeting` is true (since `large_meeting` was false in R20, and 'x'/'y' were off).  

**Applicability:**  
These rules apply when `training` is true. Other scenarios (e.g., `training` false) may require different configurations, but this trajectory does not provide evidence.  

**Citation:** Trajectory R20, steps 1–4 and final on-list.

**Additional Rule:**
5. **Device 'x' must be off when `breakout_groups` is true.**  
   - [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: ensures device x is off]  
   - This rule ensures compliance with the shared policy for breakout group setups.  
   - **Evidence:** Multiple skills (r02, r06, r13, r15) independently establish this rule, confirming its validity.
