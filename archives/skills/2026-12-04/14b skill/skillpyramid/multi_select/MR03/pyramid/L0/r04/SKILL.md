---
name: multi-select-mr03-r04
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**  
- When `training` is **true**, `large_meeting` is **true**, and `breakout_groups` is **true**, devices **a**, **b**, and **d** must be **on**.  
- When `breakout_groups` is **true**, device **y** must be **off**.  

**Applicability:**  
This configuration was observed in trajectory **R04** for the given booking attributes. The initial state included devices **e** and **f** as on, which were preserved in the final target state. These may represent baseline devices always required regardless of attributes, but this is not confirmed by this example alone.  

**Unresolved Alternatives:**  
- The role of `presentation` and `remote_attendees` (both **false** here) in device control is untested.  
- Whether **e** and **f** are always-on devices or conditionally required by other attributes (e.g., `large_meeting`) remains unresolved.  
- No evidence confirms that **a**, **b**, or **d** are **never** required in other scenarios (e.g., without `training` or `breakout_groups`).  

**Excluded Possibilities:**  
- The scenario where `breakout_groups` is **true** but **y** remains **on** is ruled out by this example.  
- The combination of `training` and `large_meeting` without `breakout_groups` is not tested here.  

**Caveat:**  
A single example cannot establish universal rules. Further data is needed to validate these patterns or identify exceptions.
