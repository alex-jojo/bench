---
name: multi-select-mr07-r02
description: |
  Provisional Skill: Breakout Groups Setup
---

### Provisional Skill: Breakout Groups Setup

**Rule:**  
When `breakout_groups` is **true**, devices **e** and **f** must be **on**, and devices **a** and **x** must be **off**.  

**Evidence for Inclusion:**  
- In trajectory **R02**, `breakout_groups` was **true**, and the user turned **e** and **f** on (earning rewards) while turning **a** and **x** off (with **x** earning a reward for being turned off). This aligns with the observed actions in the failed attempt.  

**Evidence for Exclusion:**  
- No evidence suggests that `presentation`, `remote_attendees`, `training`, or `large_meeting` directly affect devices **e**, **f**, **a**, or **x** in this context.  

**Unresolved Alternatives:**  
- The task failed despite the above changes, suggesting other devices or conditions (e.g., `remote_attendees` or `training`) might require additional adjustments. For example, devices **b** and **d** remained on in the final state, but their required status is unresolved.  
- The policy may require **more than two attributes** (e.g., `breakout_groups` + `remote_attendees`) to determine device states, which this single instance does not confirm.  

**Applicability:**  
This rule applies specifically to `breakout_groups` being **true**. It does not override other attributes unless further evidence links them to device states.  

**Citations:**  
- Trajectory **R02**: `breakout_groups` = true, actions on **e**, **f**, **a**, and **x**.  
- Task success = false, indicating incomplete or incorrect configuration despite the above changes.
