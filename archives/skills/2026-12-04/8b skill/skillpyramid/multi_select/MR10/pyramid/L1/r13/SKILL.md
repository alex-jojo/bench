---
name: multi-select-mr10-r13
description: |
  Manages device setup for training sessions with breakout groups by reusing shared configuration logic, while handling other attribute-specific requirements
---

**Skill:**  
When `training` is true **and** `breakout_groups` is true, reuse the shared configuration for devices 'a', 'b', and 'y' via the canonical skill `activate-a-b-deactivate-y`. This ensures 'a' and 'b' are on, and 'y' is off under these conditions. Additional logic handles other attribute combinations as needed.

**Observations:**  
- The initial state had devices **d** and **y** on, but the final target state (after setting **a**, **b**, and turning **y** off) included **a**, **b**, and **d**. This implies **y** was incorrect in the initial state and required deactivation.  
- The reward points (1 for each correct toggle) confirm that **a** and **b** were in the wrong state initially and needed activation, while **y** was incorrect and needed deactivation.  

**Unresolved Alternatives:**  
- Device **d**’s state (on in the final setup) might depend on other attributes (e.g., `large_meeting` or `presentation`), but the evidence does not clarify this.  
- The policy allows devices to depend on up to two attributes, but this rule only addresses the combination of `training` and `breakout_groups`. Other attribute combinations (e.g., `presentation` and `remote_attendees`) may require additional rules.  

**Excluded Possibility:**  
- The initial state of **y** being on was incorrect for the given booking attributes (remote_attendees: false), so **y** is not required when remote attendees are absent. This rules out the possibility that **y** is always on.  

**Citation:**  
Trajectory R13 demonstrates that activating **a** and **b** and deactivating **y** led to a successful setup under the given attributes.

[reuse skill: activate-a-b-deactivate-y | when: training is true and breakout_groups is true | provides: a and b on, y off]
