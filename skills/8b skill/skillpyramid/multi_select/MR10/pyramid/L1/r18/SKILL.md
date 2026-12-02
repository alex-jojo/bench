---
name: multi-select-mr10-r18
description: |
  Configures devices for large meetings with breakout groups, including training-specific device states
---

### Provisional Skill: Device Configuration for Large Meetings with Breakout Groups  
**Supported Rule**:  
When `large_meeting` is true and `breakout_groups` is true, the following devices are adjusted:  
- **Turn off** device `c` (initially on).  
- **Turn off** device `e` (initially on).  
- **Turn on** device `d` (initially off).  

**Applicability**:  
This rule applies to the recorded conditions (`large_meeting=true`, `breakout_groups=true`) and aligns with the observed steps in trajectory **R18**. The adjustments to devices `c`, `d`, and `e` match the actions taken in the steps, with rewards confirming correctness for toggling `c` and `e` (reward=1) and no reward for `d` (possibly due to redundancy or a non-target device).  

**Unresolved Alternatives**:  
1. **Device `a` and `b`**: The policy does not specify their state, but they remained on in the final configuration. This could imply they are always required (e.g., for lighting or basic setup), but this is not confirmed by the evidence.  
2. **Device `d`**: The reward for turning it on was 0, suggesting it may not have been part of the target state or that its state was already correct. This contradicts the observed action, leaving ambiguity about its role.  

**Excluded Possibilities**:  
- The evidence rules out the need to toggle devices `a` or `b` in this scenario, as they were left unchanged and the task failed despite their inclusion.  
- The final state (`a`, `b`, `d`) does not match the initial on-list (`a`, `b`, `c`, `e`), confirming that adjustments were necessary for `c`, `d`, and `e`.  

**Caveats**:  
A single episode cannot establish universal rules. Further testing is required to confirm if `d` is a required device or if other devices (e.g., `a`, `b`) have implicit requirements.

## Workflow
1. [reuse skill: activate-a-b-deactivate-y | when: training and breakout_groups | provides: a and b on, y off]
2. Turn off device **c** if it is on  
3. Turn off device **e** if it is on  
4. Turn on device **d** if it is off
