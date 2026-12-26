---
name: multi-select-mr04-r01
description: |
  Provisional Skill for Instance R01 with shared breakout group capability
---

### Provisional Skill for Instance R01

**Supported Rule**:  
When `breakout_groups` is **true**, devices **f** must be **on**, and devices **d** and **x** must be **off**. This aligns with the observed actions in trajectory R01, where these changes were made to achieve a successful setup.

**Applicability**:  
- **Evidence for inclusion**:  
  - In R01, `breakout_groups` was true, and the successful setup required turning **f** on (initially off) and **d**/**x** off (initially on).  
  - The final on-list `["a", "b", "f"]` matched the target state after these adjustments.  

- **Evidence for exclusion**:  
  - Other attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`) were all false in this booking. No changes were made to devices **a** or **b**, suggesting they are either always-on or unaffected by this configuration.  

**Unresolved Alternatives**:  
- The policy allows for device states to depend on up to two attributes. However, this case only involved `breakout_groups`. Other attributes (e.g., `training` or `large_meeting`) could influence device states in untested scenarios.  
- The role of **a** and **b** (left on without modification) remains unresolved. They may be always-on, or their state could depend on other attributes not present here.  

**Caveats**:  
- A single episode cannot confirm universal rules. This skill applies provisionally to cases where `breakout_groups` is true, but further data is needed to validate or refine it.  
- No evidence rules out other dependencies (e.g., `training` or `remote_attendees`) for devices **d**, **x**, or **f** in different contexts.  

**Trajectory Reference**:  
- R01: `breakout_groups` = true, initial on-list `["a", "b", "d", "x"]` → final on-list `["a", "b", "f"]` after adjusting **d**, **x**, and **f**.

## Workflow
1. Check if `breakout_groups` is true in the booking attributes
2. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f enabled]
3. If devices **d** and **x** are on, turn them off using set_device("d", false) and set_device("x", false)
4. Confirm final on-list matches `["a", "b", "f"]`

## Verification
- Device **f** must be in the on-list when `breakout_groups` is true (ensured by reused skill)
- Devices **d** and **x** must be off (explicitly verified in this skill)
- No other device state changes are required for this specific rule

## Constraints / Guardrails
- This rule only applies when `breakout_groups` is true
- Other attributes (presentation, remote_attendees, training, large_meeting) do not affect this specific requirement
- This capability should be reused in skills that handle breakout group configurations
- The explicit off-actions for **d** and **x** are specific to this instance and not part of the shared capability
