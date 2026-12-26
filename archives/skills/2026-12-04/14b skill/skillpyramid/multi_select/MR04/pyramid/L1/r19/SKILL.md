---
name: multi-select-mr04-r19
description: |
  Provisional Skill with Reuse Reference:
---

### Provisional Skill:  
**When `presentation`, `remote_attendees`, `training`, and `large_meeting` are all true (and `breakout_groups` is false), devices `a`, `c`, and `e` should be turned on, while `f` and `y` should be turned off.**  

---

### Observations & Evidence:  
- **Established Conditions**:  
  - In trajectory **R19**, the booking attributes included `presentation: true`, `remote_attendees: true`, `training: true`, `large_meeting: true`, and `breakout_groups: false`.  
  - The initial state had devices `b`, `d`, `f`, `x`, `y` on.  
  - The steps turned **on** `a`, `c`, `e` (earning rewards) and **off** `f`, `y` (also earning rewards).  
  - Despite these changes, the final `task_success` was **false**, indicating the target state was not fully met.  

- **Untested Possibilities**:  
  - The policy might require additional devices (e.g., `x`) to be on or off under these conditions.  
  - The failure could stem from an unaddressed device (e.g., `x` was left on, but the target might require it to be off).  
  - The `large_meeting` attribute might interact with other attributes in ways not observed here.  

- **Unresolved Alternatives**:  
  - The setup policy could depend on combinations of attributes not tested in this case (e.g., `training` and `breakout_groups` together).  
  - The failure might reflect a misstep in the process (e.g., `ready()` called prematurely).  

---

### Notes:  
- This rule applies **only** to the observed combination of attributes.  
- A single example cannot confirm universal rules (e.g., "always on" or "never on").  
- Further testing is needed to validate or refine this provisional skill.  

Cite: Trajectory **R19** (initial_on, steps, task_success).

## Workflow
1. Check if `presentation`, `remote_attendees`, `training`, and `large_meeting` are all true, and `breakout_groups` is false.
2. If device `a` is off, turn it on using `set_device("a", true)`.
3. If device `c` is off, turn it on using `set_device("c", true)`.
4. If device `e` is off, turn it on using `set_device("e", true)`.
5. If device `f` is on, turn it off using `set_device("f", false)`.
6. If device `y` is on, turn it off using `set_device("y", false)`.
7. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f must be on]
8. Confirm the updated on-list matches the target state.
