---
name: multi-select-mr07-r10
description: |
  Skill with reuse of shared device control logic for breakout groups
---

### Skill:  
When `remote_attendees` is true and `large_meeting` is true, ensure devices `a` and `b` are on, and device `x` is off. Device `d`’s state depends on unresolved factors (e.g., breakout groups or training status).  

### Observations:  
- **Corrected switches**:  
  - `a` (initially off → on, reward 1).  
  - `b` (initially off → on, reward 1).  
  - `x` (initially on → off, reward 1).  
- **Unresolved**: Device `d` remained on, but its target state is unclear. The policy does not explicitly tie `d` to the given attributes.  
- **Task failure**: Final state (`a`, `b`, `d` on) did not meet the target, possibly due to `d` being incorrectly left on or another unaddressed device.  

### Exclusions:  
- **Rules out**: The initial state of `d` being on was not inherently incorrect (no evidence it should be off).  
- **Untested**: Whether `d` requires additional conditions (e.g., `training` or `breakout_groups`).  

### Alternatives:  
- `d` may be required on for large meetings regardless of other attributes.  
- A missing device (e.g., `c`) could have been critical but was not addressed in the steps.  

**Trajectory ID**: R10.

## Workflow
1. [reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups: true | provides: ensures devices a and b are on]  
2. If `remote_attendees` is true and `large_meeting` is true:  
   - Set device `a` to on if off.  
   - Set device `b` to on if off.  
   - Set device `x` to off if on.  
3. Monitor device `d` state, but do not alter unless explicitly required by other rules.
