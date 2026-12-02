---
name: multi-select-mr02-r08
description: |
  Skill: Device Configuration Based on Booking Attributes
---

### Skill: Device Configuration Based on Booking Attributes  
**Rules Applied:**  
1. **Device 'a'** is required **if remote_attendees is true** (confirmed by `remote_attendees: true` in the booking).  
2. **Device 'b'** is required **if training is true** (confirmed by `training: true`).  
3. **Devices 'd' and 'e'** are required **if large_meeting is true** (confirmed by `large_meeting: true`).  
4. **Device 'f'** is required **if breakout_groups is true**; otherwise, it must be off (confirmed by `breakout_groups: false` and the action to turn it off).  

**Observations:**  
- The initial state included `f` as on, but it was explicitly turned off in the trajectory, aligning with the rule that `f` is off when `breakout_groups` is false.  
- The success of the task confirms that the target state for devices `a`, `b`, `d`, and `e` was on, while `f` was off.  

**Unresolved Alternatives:**  
- **Device 'f'** could be governed by another attribute (e.g., `presentation`), but the evidence here rules out this possibility.  
- **Devices 'd' and 'e'** might depend on additional factors (e.g., `remote_attendees`), but the trajectory does not provide evidence to confirm or refute this.  

**Caveats:**  
- This skill is provisional and derived from a single episode. It does not establish universal rules (e.g., "always on" or "never on").  
- Other configurations may exist for devices not explicitly addressed in this example (e.g., device 'c').  

**Cited Evidence:**  
- Trajectory `R08` (steps 1–4), where `a`, `b`, `d`, and `e` were set to on, and `f` was turned off.  
- Task success confirms the final state matched the target.
