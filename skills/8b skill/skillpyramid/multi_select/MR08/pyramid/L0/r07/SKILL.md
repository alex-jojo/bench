---
name: multi-select-mr08-r07
description: |
  Skill: Device Configuration for Remote and Large Meetings
---

### Skill: Device Configuration for Remote and Large Meetings  
**Rules:**  
1. **Remote attendees (true)** require devices `a` and `b` to be **on** (confirmed by rewards for setting these switches).  
2. **Large meeting (true)** may necessitate additional devices, but **device `y`** was incorrectly activated (no reward, task failed).  
3. **Initial on devices `d`, `e`, `f`** must be evaluated:  
   - `f` was turned **off** (correct, as it started incorrectly).  
   - `d` and `e` remained **on** (untested if required by large_meeting).  
4. **Unresolved alternative:** Device `y`’s purpose is unclear (could relate to breakout groups or training, but `breakout_groups` and `training` are false here).  

**Exclusions:**  
- Device `f` was correctly disabled, ruling out its necessity.  
- `y`’s activation was incorrect, indicating it is not part of the fixed policy for this booking.  

**Unresolved:** Whether `d` and `e` are required by large_meeting (no explicit policy rule).  

**Evidence:**  
- Trajectory R07: Rewards for `a`, `b`, and `f` off; task failure after adding `y`.  
- Policy attributes: `remote_attendees` and `large_meeting` drive device states.  

**Applicability:** This skill applies to bookings with `remote_attendees` and `large_meeting` true, but `y`’s role remains ambiguous.
