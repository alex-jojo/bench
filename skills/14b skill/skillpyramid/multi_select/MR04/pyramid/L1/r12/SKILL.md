---
name: multi-select-mr04-r12
description: |
  Provisional Skill for Room Setup with Breakout Group Handling
---

### Provisional Skill for Room Setup with Breakout Group Handling

**Supported Rules (Observations):**  
- **Device `b` is required when `training` is true.**  
  - In this case, `training: true` and `b` was turned on (initially off).  
- **Device `d` is required when `presentation` is true.**  
  - Here, `presentation: true` and `d` was turned on (initially off).  
- **Device `a` remains on regardless of initial state.**  
  - `a` was already on in the initial state and remained on in the final target.  

**Excluded Possibilities (Evidence Rules Out):**  
- **Devices `c` and `y` are not required when `training` and `presentation` are both true.**  
  - These were explicitly turned off during the setup process.  
- **Device `f` is not required unless `breakout_groups` is true.**  
  - This condition is delegated to the breakout-groups-enable-f skill.  

**Unresolved Alternatives (Untested):**  
- **Whether `a` is required for all bookings or only in specific contexts (e.g., `training` or `presentation`).**  
- **If other attributes (e.g., `large_meeting`, `breakout_groups`) influence device states in this configuration.**  
- **Whether `b` or `d` are required in other combinations of attributes (e.g., `training: true` but `presentation: false`).**  

**Citations:**  
- Trajectory `R12` shows `training: true`, `presentation: true`, and the final on-list `["a", "b", "d"]`.  
- Initial on-list `["a", "c", "f", "y"]` was modified to exclude `c`, `f`, and `y`.  

**Applicability:**  
This skill applies to bookings with `training: true` and `presentation: true`. It does not generalize to other attribute combinations without further evidence.

## Workflow
1. Check if `training` is true in the booking attributes. If so, ensure device `b` is on.
2. Check if `presentation` is true in the booking attributes. If so, ensure device `d` is on.
3. Confirm device `a` remains on regardless of initial state.
4. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f is on]
5. Exclude devices `c` and `y` from the on-list if they are present.

## Verification
- Device `b` must be in the on-list when `training` is true.
- Device `d` must be in the on-list when `presentation` is true.
- Device `a` must remain on regardless of initial state.
- Device `f` must be in the on-list when `breakout_groups` is true (handled by reuse reference).
- Devices `c` and `y` must not be in the on-list when `training` and `presentation` are both true.

## Constraints / Guardrails
- This rule only applies when `training: true` and `presentation: true`.
- Other attributes (e.g., `breakout_groups`) may influence device `f` through the reuse reference.
- This capability should be reused in skills that handle breakout group configurations.

## Output
- Final on-list containing `["a", "b", "d"]` when `training` and `presentation` are both true, with `f` enabled if `breakout_groups` is true.
