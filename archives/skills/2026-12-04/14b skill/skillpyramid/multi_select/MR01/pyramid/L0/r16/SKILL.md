---
name: multi-select-mr01-r16
description: |
  Provisional Skill for Instance R16
---

### Provisional Skill for Instance R16

**Supported Rule**:  
When `presentation` is true **and** `remote_attendees` is true, devices **a**, **b**, **c**, and **d** must be on. Devices **f** and **x** must be off.  

**Applicability**:  
This rule applies to the current booking attributes:  
- `presentation`: true  
- `remote_attendees`: true  
- `training`: false  
- `large_meeting`: false  
- `breakout_groups`: false  

**Evidence**:  
- The successful task in **R16** required turning on **a**, **b**, **c**, and **d** (initially off) and turning off **f** and **x** (initially on). The final on-list `["a","b","c","d"]` matched the target state for a successful outcome.  
- The reward increments (1 per switch set to target) confirm that these changes were necessary.  

**Unresolved Alternatives**:  
- **Untested Possibilities**: Whether other attribute combinations (e.g., `presentation` true + `training` true) require different device states.  
- **Excluded Possibilities**: The evidence rules out **f** and **x** being required in this specific scenario (they were turned off and left off).  

**Caveats**:  
- A single example cannot confirm universal rules. This skill is provisional and specific to the observed attributes.  
- Alternative explanations (e.g., device-specific roles unrelated to attributes) remain possible without the device catalog.  

**Trajectory Reference**:  
- Episode **R16** (task_success: true, final on-list: `["a","b","c","d"]`).
