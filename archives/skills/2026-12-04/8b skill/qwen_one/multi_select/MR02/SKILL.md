

### Reusable Skill: Room Setup Policy Based on Booking Attributes

**Supported Rules:**
1. **Breakout Groups (breakout_groups = true):**  
   - Turn **on** devices `a` and `b`.  
   - If `large_meeting = true`, turn **on** `d`, `e`, and `f`.  
   - If `training = true`, turn **on** `c`.  
   - If `presentation = true`, turn **on** `c` and `e`.  
   - If `remote_attendees = true`, turn **on** `y` **only if** `breakout_groups = false`.  

2. **Large Meeting (large_meeting = true):**  
   - Turn **on** `d`, `e`, and `f` **regardless of breakout_groups**.  

3. **Training (training = true):**  
   - Turn **on** `c`.  

4. **Presentation (presentation = true):**  
   - Turn **on** `c` and `e`.  

5. **Remote Attendees (remote_attendees = true):**  
   - Turn **on** `y` **only if** `breakout_groups = false`.  

**Applicability:**  
- **Conflicts:** When `breakout_groups = true`, `y` is **not** required, even if `remote_attendees = true`.  
- **Unresolved Alternatives:**  
  - In cases where `training = true` and `large_meeting = true`, the necessity of `f` is unclear (e.g., R06).  
  - Whether `d` is always required for `large_meeting` (e.g., R05 vs. R08).  

**Citations:**  
- **R01, R04, R05, R08, R09, R12, R13, R16, R17, R20** validate rules for `a`, `b`, `c`, `d`, `e`, and `f`.  
- **R03, R07, R11** show `y` is excluded when `breakout_groups = true`.  
- **R02, R06, R10** highlight potential conflicts in `training` and `large_meeting` interactions.  

**Final Step:** Call `ready()` after all required devices are on and others are off.