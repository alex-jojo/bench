

### Reusable Skill: Room Setup Based on Booking Attributes

**Supported Rules:**
1. **Always On Devices:**  
   - `a` and `b` are always required to be on regardless of other attributes.  
   - *Evidence:* All successful trajectories (R01, R04, R05, R08, R09, R12, R13, R16, R17, R20) have `a` and `b` on in the final state. Failed cases (R02, R07, R10, R14, R15, R18, R19) either lack these or turn them off, leading to failure.

2. **Breakout Groups (`breakout_groups` = true):**  
   - Turn on `f`.  
   - *Evidence:* Success in R01 (breakout_groups = true, `f` on), R04 (breakout_groups = true, `f` on), R05 (breakout_groups = true, `f` on), R13 (breakout_groups = true, `f` on), R20 (breakout_groups = true, `f` on).  
   - *Counterexample:* R02 (breakout_groups = true, `f` on but task failed due to missing `e`).

3. **Remote Attendees (`remote_attendees` = true):**  
   - Turn on `e`.  
   - *Evidence:* Success in R05 (remote_attendees = true, `e` on), R08 (remote_attendees = true, `e` on), R17 (remote_attendees = true, `e` on).  
   - *Counterexample:* R02 (remote_attendees = true, `e` off → task failed).

4. **Large Meeting (`large_meeting` = true):**  
   - Turn on `d`.  
   - *Evidence:* Success in R04 (large_meeting = true, `d` on), R05 (large_meeting = true, `d` on), R08 (large_meeting = true, `d` on), R16 (large_meeting = true, `d` on), R17 (large_meeting = true, `d` on).  
   - *Counterexample:* R01 (large_meeting = false, `d` off → success).

5. **Training (`training` = true):**  
   - Turn on `f` (redundant with breakout_groups rule).  
   - *Evidence:* Success in R04 (training = true, `f` on), R16 (training = true, `f` on).  
   - *Counterexample:* R02 (training = true, `f` on but task failed due to missing `e`).

**Unresolved Alternatives:**  
- **Conflict between `training` and `breakout_groups`:**  
  - Both may require `f`, but `breakout_groups` takes precedence in R04 and R05.  
  - *Evidence:* R04 (training = true, breakout_groups = true, `f` on).  
  - *Counterexample:* R02 (training = true, breakout_groups = true, `f` on but task failed due to missing `e`).  

- **Device `y`:**  
  - Appears in some initial states but is not consistently required.  
  - *Evidence:* R01 (initial `y` off, final `y` off), R07 (initial `y` on, final `y` on), R19 (initial `y` on, final `y` off).  

**Implementation:**  
- Always set `a` and `b` to `true`.  
- For each attribute, check if it’s true and activate the corresponding device (`f`, `e`, or `d`).  
- Turn off any device not required by the rules (e.g., `x`, `y`, or initial incorrect devices).  
- Call `ready()` only when all required devices are on and others are off.  

**Applicability:**  
- Works for all trajectories where attributes align with the rules.  
- Fails in cases where multiple attributes conflict (e.g., `remote_attendees` and `breakout_groups` both require devices not fully addressed).  

**Citations:**  
- R01, R04, R05, R08, R09, R12, R13, R16, R17, R20 (successful cases).  
- R02, R07, R10, R14, R15, R18, R19 (failed cases with unresolved conflicts).