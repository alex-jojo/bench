---
name: multi-select-mr02-r12
description: |
  Skill: Provisional Room Setup Rules for Training with Presentation
---

### Skill: Provisional Room Setup Rules for Training with Presentation  
**Applicability:** When `presentation: true`, `training: true`, `large_meeting: false`, `breakout_groups: false`, and `remote_attendees: false`.  
**Supported Rules:**  
1. **Device 'a' must be on** if `presentation: true` (observed in R12, where 'a' remained on after initial state).  
2. **Device 'b' must be on** if `training: true` (R12 required turning 'b' on, earning a reward).  
3. **Device 'c' must be on** if `large_meeting: false` (R12 retained 'c' from initial state; no action needed).  
4. **Devices 'f' and 'y' must be off** when `training: true` and `presentation: true` (R12 turned them off, earning rewards).  

**Unresolved Alternatives:**  
- Could `breakout_groups: false` influence 'c' independently of `large_meeting`? (Evidence does not rule this out.)  
- Might `remote_attendees: false` affect other devices (e.g., 'f' or 'y')? (Not tested here; trajectory R12 does not address this.)  

**Evidence Cited:**  
- R12: Steps 1–3 adjusted 'b', 'f', and 'y' to match the target state, confirming rules for 'a', 'b', and 'c'.  
- Final `ready()` call succeeded with `on: ["a","b","c"]`, validating the target state.  

**Excluded Possibility:**  
- Devices 'f' and 'y' are not required in this configuration (confirmed by their deactivation in R12).  

**Limitation:** This skill applies only to the specific booking attributes in R12. Other scenarios (e.g., `large_meeting: true`) require separate rules.
