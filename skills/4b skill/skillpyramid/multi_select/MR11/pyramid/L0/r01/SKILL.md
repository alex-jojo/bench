---
name: multi-select-mr11-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When `breakout_groups` is true, the following devices must be on: `a`, `b`, and `f`. Devices `d` and `x` must be off. This is supported by the trajectory where `breakout_groups` was true, and the final on-list included `a`, `b`, `f` (with `d` and `x` turned off).  

**Evidence for Inclusion:**  
- **`a`**: On in the final state, consistent with `breakout_groups` being true.  
- **`b`**: On in the final state, consistent with `breakout_groups` being true.  
- **`f`**: Turned on in the final state, consistent with `breakout_groups` being true.  

**Evidence for Exclusion:**  
- **`d`**: Initially on but turned off, ruled out as required when `breakout_groups` is true.  
- **`x`**: Initially on but turned off, ruled out as required when `breakout_groups` is true.  

**Unresolved Alternatives:**  
- No other attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`) are true in this case, so their potential influence on device states is untested.  
- The policy allows devices to be required by up to two attributes, but this case only involves `breakout_groups`, leaving open the possibility of other combinations in different scenarios.  

**Applicability:**  
This rule applies to the current booking’s attributes (`breakout_groups: true`) and aligns with the trajectory’s successful outcome.
