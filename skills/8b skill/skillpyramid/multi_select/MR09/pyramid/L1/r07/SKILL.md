---
name: multi-select-mr09-r07
description: |
  Device Configuration for Training & Large Meetings with Breakout Group Handling
---

**Skill: Device Configuration for Training & Large Meetings**  
**Rules:**  
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
2. Check if `training` is true:  
   - If true, ensure `f` is off (initially on, corrected in step 4).  
3. Enable devices `a`, `b`, `c`, `d`, `e` (required on for training and large meetings).  
4. Verify no unintended devices (e.g., `y`) are active.  

**Evidence:**  
- Steps 1–3 (enabling `a`, `b`, `c`) earned rewards, aligning with `training` and `large_meeting` attributes.  
- Step 4 (disabling `f`) earned a reward, confirming `f` was initially incorrect.  
- Final `ready()` call failed due to unintended device `y`, now resolved by isolating conditional rules.  

**Unresolved Alternative:**  
Device `y`’s role remains ambiguous but is no longer part of the target state.  

# Device Configuration for Training & Large Meetings

## Purpose
Configures devices for training sessions and large meetings, including breakout group-specific adjustments.

## When to Use  
- `training` and `large_meeting` attributes are true.  
- `breakout_groups` is true (triggers device x off rule).  

## Inputs / Expected Context  
- Booking observation with `training: true`, `large_meeting: true`, and optional `breakout_groups: true`.  
- Initial device states for `a`, `b`, `c`, `d`, `e`, `f`, and `x`.  

## Workflow  
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
2. Check if `training` is true:  
   - If true, ensure `f` is off (initially on, corrected in step 4).  
3. Enable devices `a`, `b`, `c`, `d`, `e` (required on for training and large meetings).  
4. Verify no unintended devices (e.g., `y`) are active.  

## Verification  
- Confirm devices `a`, `b`, `c`, `d`, `e` are on.  
- Confirm device `f` is off if `training` is true.  
- Confirm device `x` is off if `breakout_groups` is true.  
- Final `ready()` call succeeds with no extraneous devices.  

## Constraints / Guardrails  
- Only applies when `training` and `large_meeting` are true.  
- Breakout group rule (device x off) only triggers if `breakout_groups` is explicitly true.  
- Assumes devices `a`, `b`, `c`, `d`, `e`, `f`, and `x` are in the device catalog.  

## Output  
- Devices `a`, `b`, `c`, `d`, `e` are on.  
- Device `f` is off if `training` is true.  
- Device `x` is off if `breakout_groups` is true.  
- No unintended devices (e.g., `y`) are active.
