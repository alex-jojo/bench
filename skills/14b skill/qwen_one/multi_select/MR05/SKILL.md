

### Skill: Room Setup Policy Based on Booking Attributes

**Supported Rules:**

1. **Breakout Groups (breakout_groups = true):**  
   - **Turn on:** Devices `a` and `b`.  
   - **Turn off:** Devices `d`, `x`, `f`, and `y` (unless overridden by other attributes).  
   - *Evidence:*  
     - R01, R03, R04, R05, R10, R13, R20: Breakout groups true correlates with `a`/`b` on and `d`/`x`/`f`/`y` off in successful setups.  
     - *Counterexample:* R05 (remote_attendees true) turned on `d` and `f` despite breakout_groups true, suggesting exceptions for remote_attendees.

2. **Presentation (presentation = true):**  
   - **Turn on:** Devices `a` and `c`.  
   - *Evidence:*  
     - R09, R12, R16, R19: Presentation true correlates with `a` and `c` on.  
     - R13 (presentation and training true) also included `e` (see training rule).

3. **Training (training = true):**  
   - **Turn on:** Device `e`.  
   - *Evidence:*  
     - R02, R04, R07, R08, R12, R13, R14, R15, R18, R20: Training true correlates with `e` on.  
     - *Counterexample:* R07 (training true) failed to turn off `y`, but task success was false, not necessarily due to `e`.

4. **Large Meeting (large_meeting = true):**  
   - **Turn on:** Device `d`.  
   - *Evidence:*  
     - R03, R04, R05, R10, R15, R17, R19: Large meetings correlate with `d` on.  
     - *Counterexample:* R04 (large_meeting true) did not turn on `d` but succeeded, suggesting `d` may not be strictly required when other attributes are present.

5. **Remote Attendees (remote_attendees = true):**  
   - **Turn on:** Device `f`.  
   - *Evidence:*  
     - R05, R06, R08, R10, R14, R16, R17, R18, R20: Remote attendees true correlates with `f` on.  
     - *Counterexample:* R06 (remote_attendees true) failed, possibly due to incorrect handling of `x` (see unresolved).

---

**Unresolved Alternatives:**

- **Interactions between attributes:**  
  - When multiple attributes are true (e.g., `presentation` + `training` + `breakout_groups`), prioritization of device states is unclear. For example, R13 (presentation + training + breakout_groups) turned on `a`, `b`, `c`, `e` (all rules applied), but R04 (training + large_meeting + breakout_groups) omitted `d` despite large_meeting true.  
  - *Resolution:* Further data is needed to confirm whether `d` is required for large_meeting when breakout_groups is true.

- **Device `x` and `y`:**  
  - These are often turned off in breakout_groups scenarios (R01, R03, R04), but exceptions exist (R05 turned on `f` with remote_attendees).  
  - *Resolution:* `x` and `y` may be off by default unless specific attributes (e.g., remote_attendees) override.

---

**Final Policy:**  
- For breakout_groups = true: Turn on `a` and `b`, turn off `d`, `x`, `f`, `y` (unless remote_attendees = true).  
- For presentation = true: Ensure `a` and `c` are on.  
- For training = true: Ensure `e` is on.  
- For large_meeting = true: Ensure `d` is on (unless breakout_groups = true).  
- For remote_attendees = true: Ensure `f` is on.  

*Note: Conflicts between attributes (e.g., breakout_groups + remote_attendees) require prioritization, which may depend on the venue’s specific policy not captured in the data.*