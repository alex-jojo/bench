---
name: multi-select-mr04-r01
description: |
  Enable device f when breakout_groups is true using attribute-based state determination
---

### Provisional Skill:  
**When `breakout_groups` is true, device `f` must be on.**  

### Observations:  
- **Booking context**: `breakout_groups` was true, while `presentation`, `remote_attendees`, `training`, and `large_meeting` were false.  
- **Device actions**:  
  - Device `f` was turned on (initially off) in step 2, contributing to the final on-list `["a", "b", "f"]`.  
  - The task succeeded with this configuration, indicating `f` was required.  
- **Evidence**: The trajectory (R01) confirms that enabling `f` was critical for success under `breakout_groups` = true.  

### Exclusions:  
- **Rule out**: `f` is not required when `breakout_groups` is false (no evidence in this case).  
- **Unresolved**: Other devices (e.g., `a`, `b`) may have default requirements, but their rules are not tested here.  

### Alternative Explanations:  
- **Possibility**: `a` and `b` might always be required, but this is not confirmed by the data.  
- **Possibility**: `f` could depend on additional attributes (e.g., `training`), but the current booking lacks such attributes to test this.  

### Citation:  
Trajectory R01 shows that enabling `f` under `breakout_groups` = true led to success. No other device configurations are tested in this instance.

[reuse skill: set-device-states-by-attributes | when: breakout_groups is true | provides: device f state determination]

### Workflow  
1. **Check condition**: If `breakout_groups` is true, trigger the attribute-based device state determination skill.  
2. **Delegate logic**: Use `set-device-states-by-attributes` to handle device `f` configuration.  
3. **Verify outcome**: Confirm device `f` is on in the final on-list.  

### Constraints / Guardrails  
- Only apply this rule when `breakout_groups` is explicitly true.  
- Relies on `set-device-states-by-attributes` for device state calculations.  
- Does not handle device `f` configuration when `breakout_groups` is false.
