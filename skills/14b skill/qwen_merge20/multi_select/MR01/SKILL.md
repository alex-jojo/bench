

```markdown
# Room Setup Policy Skill for MR01

## Application Procedure
1. **Assess Booking Attributes**: Confirm the current booking's status for `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Determine Required Devices**: Use the conditional rules below to identify which devices must be on/off.
3. **Execute Device Changes**: Use `set_device(device, on)` to adjust switches to their required states, one at a time.
4. **Verify Completion**: Call `ready()` only when all required devices are on and others are off, or when the initial state already matches the target.

---

## Conditional Rules

### Breakout Groups (breakout_groups: true)
- **Required On**:  
  - **a**, **b** (when `breakout_groups` is true and `training` is false)  
  - **d**, **e**, **f** (when `breakout_groups` is true and `large_meeting` is true)  
  - **a**, **c**, **e** (when `breakout_groups` is true and `training` is true)  
- **Required Off**:  
  - **y** (when `breakout_groups` is true and `training` is false)  
  - **d**, **y** (when `breakout_groups` is true and `training` is true)  
  - **x** (when `breakout_groups` is true and `large_meeting` is true)  

### Remote Attendees + Training (remote_attendees: true and training: true)
- **Required On**:  
  - **b**, **d**, **e** (when `remote_attendees` and `training` are true, and `large_meeting` is false)  
  - **a**, **b**, **c** (when `remote_attendees`, `training`, and `large_meeting` are true)  
- **Required Off**:  
  - **f** (when `training` is true, regardless of other attributes)  

### Presentation + Remote Attendees (presentation: true and remote_attendees: true)
- **Required On**:  
  - **a**, **b**, **c**, **d** (when `presentation` and `remote_attendees` are true, and `large_meeting` is false)  
  - **a**, **b**, **f** (when `presentation` and `remote_attendees` are true, and `large_meeting` is false)  
- **Required Off**:  
  - **f**, **x** (when `presentation` and `remote_attendees` are true, and `large_meeting` is false)  

### Presentation + Training + Large Meeting (presentation: true, training: true, large_meeting: true)
- **Required On**:  
  - **a**, **b**, **c**, **e** (when `presentation`, `training`, and `large_meeting` are true)  
- **Required Off**:  
  - **d**, **f**, **y** (when `presentation`, `training`, and `large_meeting` are true)  

### Large Meeting + Breakout Groups (large_meeting: true and breakout_groups: true)
- **Required On**:  
  - **a**, **b**, **d**, **f** (when `large_meeting` and `breakout_groups` are true)  
- **Required Off**:  
  - **f**, **y** (when `large_meeting` and `breakout_groups` are true)  

---

## Unresolved Cases
1. **Conflicting Device Requirements**:  
   - **a** and **b** are required in some breakout_groups scenarios, but **d**, **e**, **f** are required in others. This depends on whether `training` or `large_meeting` is also true.  
   - **f** is required off when `training` is true, but it may be on in other contexts (e.g., `presentation` and `remote_attendees`).  

2. **Ambiguous Device Roles**:  
   - **c** is sometimes on (e.g., `presentation` + `training` + `large_meeting`), but its necessity is untested in scenarios without `presentation`.  
   - **x** is sometimes off when `breakout_groups` is true, but its role in other attributes (e.g., `remote_attendees`) is unclear.  

3. **Incomplete Target States**:  
   - In some episodes, the final on-list did not achieve `task_success`, suggesting missing devices (e.g., **g**, **h**) or untested attribute combinations (e.g., `breakout_groups` + `remote_attendees`).  

---

## Notes
- **Single Episode Limitations**: Rules derived from a single episode (e.g., `a`, `b`, `c`, `e` on for `presentation` + `training` + `large_meeting`) require validation across multiple bookings.  
- **Attribute Interactions**: Conflicts may arise when multiple attributes are true (e.g., `breakout_groups` + `training` + `large_meeting`). Prioritize rules explicitly tied to the most specific attribute combinations.  
- **Initial State Assumptions**: If a device is already in the correct state (on/off), no action is needed. Only changes to incorrect states earn rewards.  
```