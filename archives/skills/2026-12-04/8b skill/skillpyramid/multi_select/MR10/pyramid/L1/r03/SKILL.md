---
name: multi-select-mr10-r03
description: |
  Ensures device y is on when breakout_groups is true, unless training is also true
---

### Provisional Skill: Device y Must Be On When Breakout Groups Are True (with Training Check)

**Purpose**  
Ensure device `y` is on when `breakout_groups` is true, but defer to the `activate-a-b-deactivate-y` skill when `training` is also true.

**When to Use**  
- `breakout_groups` is true  
- `training` is false (this skill handles the non-training case; training scenarios use `activate-a-b-deactivate-y`)  

**Inputs / Expected Context**  
- Booking attributes: `breakout_groups: true`  
- Initial device states may vary  

**Workflow**  
1. [reuse skill: activate-a-b-deactivate-y | when: training is true | provides: training+breakout configuration]  
2. If `training` is false:  
   - Turn on device **y** if it is off  

**Verification**  
- Confirm `y` is on (unless `training` is true)  
- Ensure no unintended changes to other devices  

**Constraints / Guardrails**  
- Only applies when `breakout_groups` is true and `training` is false  
- Does not modify devices other than `y`  
- Dependent on `activate-a-b-deactivate-y` for training scenarios  

**Output**  
- Device `y` is on (unless `training` is true)
