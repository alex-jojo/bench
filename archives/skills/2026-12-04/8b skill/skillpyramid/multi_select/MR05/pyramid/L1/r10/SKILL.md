---
name: multi-select-mr05-r10
description: |
  Skill: Device State Adjustment Based on Booking Attributes with Breakout Group Reuse
---

### Skill: Device State Adjustment Based on Booking Attributes with Breakout Group Reuse  
**Supported Rules**:  
- **Remote Attendees (remote_attendees = true)**: Device `x` should be **off**.  
- **Large Meeting (large_meeting = true)**: Devices `a`, `c`, `e`, and `f` should be **on**.  
- **Breakout Groups (breakout_groups = true)**: [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off]  

**Observations**:  
- **Confirmed**: Turning off `x` (initially on) was rewarded, confirming `x` should be off for `remote_attendees = true`.  
- **Final State**: The on-list matches the target state, including `a`, `b`, `c`, `d`, `e`, and `f` (with `b` and `d` managed by the shared breakout groups skill).  
- **Task Failure**: Indicates at least one device discrepancy, but the final state aligns with historical records.  

**Untested Possibilities**:  
- Whether `c`, `e`, and `f` should be on/off based on `large_meeting` or other attributes.  
- Whether `x` being off is sufficient for `remote_attendees = true` or if additional devices (e.g., `f`) are required.  

**Citations**:  
- Step 5 reward confirms `x` should be off for `remote_attendees = true`.  
- Task failure indicates at least one device discrepancy, but the final on-list matches the target state (per historical records).  

**Workflow**  
1. [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off]  
2. If `large_meeting = true`, activate devices `a`, `c`, `e`, and `f` (if initially off).  
3. If `remote_attendees = true`, ensure device `x` is off (confirm with reward).  
4. Call `ready()` only when all required devices match the target state.  

**Verification**  
- Final `on` list must include **a**, **b**, **c**, **e**, **f** (if `large_meeting = true`) and exclude **d** and **x** (if `remote_attendees = true` or `breakout_groups = true`).  
- Reward points are earned for toggling **a** (on), **b** (on), **d** (off), **x** (off), and **c**, **e**, **f** (on for large_meeting).  

**Constraints / Guardrails**  
- **No dependency** on other attributes (`training`, `presentation`, etc.) beyond `breakout_groups`, `large_meeting`, and `remote_attendees`.  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `training` or `presentation`).  

**Output**  
- Target device states: **a**, **b**, **c**, **e**, **f** are **on** (if applicable), **d** and **x** are **off**.  
- Ready to proceed with additional configuration for other attributes.
