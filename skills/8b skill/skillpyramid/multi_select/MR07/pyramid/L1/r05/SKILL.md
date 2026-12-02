---
name: multi-select-mr07-r05
description: |
  Skill: Device Configuration for Remote and Large Meetings with Breakout Groups
---

### Skill: Device Configuration for Remote and Large Meetings with Breakout Groups  
**Rules:**  
- **Remote Attendees (true):** Devices `d`, `e`, and `f` must be **on**.  
- **Large Meeting (true):** Devices `a` and `b` must be **on**.  
- **Breakout Groups (true):** Device `c` must be **off**.  

**Applicability:**  
This rule set applies when `remote_attendees`, `large_meeting`, and `breakout_groups` are all `true`. The observed trajectory (R05) confirms that turning off `c` and enabling `d`, `e`, and `f` led to a successful setup.  

**Unresolved Alternatives:**  
- Could `a` and `b` be required for other attributes (e.g., `training`)? The evidence does not rule out this possibility, as `training` was `false` in this case.  
- Might `d`, `e`, or `f` depend on additional attributes (e.g., `presentation`)? The trajectory does not test this, so it remains unconfirmed.  

**Evidence:**  
- **Inclusion:** The final on-list (`a`, `b`, `d`, `e`, `f`) and task success (R05) validate the necessity of `a`, `b`, `d`, `e`, and `f`.  
- **Exclusion:** Device `c` was turned off, ruling out its requirement under these conditions.  
- **Untested:** No historical episode matches `training: true` to confirm or deny its impact on device states.  

**Limitation:**  
This skill is provisional and applies only to the specific combination of `remote_attendees`, `large_meeting`, and `breakout_groups` being `true`. Other attribute combinations may require different rules.

[reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups: true | provides: a and b on]

**Workflow**  
1. [reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups: true | provides: a and b on]  
2. Ensure devices `d`, `e`, and `f` are explicitly turned **on**.  
3. Ensure device `c` is turned **off**.  

**Verification**  
- Confirm devices **a**, **b**, **d**, **e**, and **f** are in the `on` state after execution.  
- Confirm device **c** is in the `off` state.  

**Constraints / Guardrails**  
- This rule delegates device `a` and `b` activation to the narrower skill `enable-devices-a-b-breakout-groups`.  
- Other device states (`d`, `e`, `f`, `c`) are managed explicitly in this skill.  
- Does not override broader rules for attributes like `training` or `large_meeting`.
