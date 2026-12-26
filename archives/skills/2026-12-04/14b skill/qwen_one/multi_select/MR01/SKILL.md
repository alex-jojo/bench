

### Skill: Room Setup Policy for Booking Attributes

**Supported Rules and Applicability:**

1. **Always Turn On Devices `a` and `b`:**  
   - **Evidence:** These devices are consistently required in successful episodes (e.g., R01, R04, R05, R08, R09, R12, R13, R16, R17, R20). Turning them off (e.g., R02) correlates with task failure.

2. **Turn On `e` When `training` or `presentation` is True:**  
   - **Evidence:**  
     - `e` is on in successful episodes with `training` (R04, R12, R13) or `presentation` (R09, R12, R19).  
     - Turning `e` off in such cases (e.g., R03, R14) leads to failure.  
   - **Counterexample:** R08 (training true, `e` on) succeeds, but R02 (training true, `e` on) fails—suggests other factors (e.g., `a`/`b` status) may override.

3. **Turn On `c` When `presentation` is True:**  
   - **Evidence:** `c` is on in successful episodes with `presentation` (R09, R12, R13, R19, R20).  
   - **Counterexample:** R06 (presentation true, `c` off) fails, but `c` might not be critical if other devices (e.g., `e`) are on.

4. **Turn On `d` When `large_meeting` is True:**  
   - **Evidence:** `d` is on in successful episodes with `large_meeting` (R04, R05, R08, R17, R19, R20).  
   - **Counterexample:** R07 (large_meeting true, `d` on) fails—likely due to `y` being on (breakout_groups false).

5. **Turn On `f` When `remote_attendees` and `large_meeting` are Both True:**  
   - **Evidence:** `f` is on in R05, R16, R20 (remote_attendees + large_meeting).  
   - **Unresolved Case:** R08 (remote_attendees + large_meeting, `f` off) succeeds, suggesting `f` may not be strictly required when breakout_groups is false.

6. **Turn Off `x` and `y` When `breakout_groups` is True:**  
   - **Evidence:** `x`/`y` are off in successful episodes with `breakout_groups` (R01, R03, R05, R15, R18, R19).  
   - **Counterexample:** R07 (breakout_groups true, `x` on) fails, but `y` is off—suggests `x` is the critical factor.

**Unresolved Alternatives:**  
- The role of `f` when `remote_attendees` and `large_meeting` are true but `breakout_groups` is false (R08 vs. R05).  
- Whether `c` is strictly required for `presentation` (R06, R14).  
- Whether `d` is required for `large_meeting` in all cases (R07, R14).  

**Conclusion:**  
The core policy prioritizes `a`, `b`, and `e` (for training/presentation), with additional context-dependent rules for `c`, `d`, `f`, and `x`/`y`. Conflicts in edge cases suggest further refinement may be needed.