

### Reusable Skill for Device Selection

**Supported Rules:**
1. **Always enable devices `a` (Main lighting)` and `b` (Door occupancy sign)`**  
   - **Applicability:** Required in all cases across all historical records.  
   - **Evidence:** All successful and failed trajectories include `a` and `b` in the final on-list.  
   - **Unresolved:** No counterexamples found for this rule.

2. **Enable `c` (Projector)` if `presentation` is true**  
   - **Applicability:** Required when `presentation` is explicitly planned.  
   - **Evidence:** Trajectories with `presentation=true` (e.g., R01, R02, R04, R09, R10, R14) consistently enable `c`.  
   - **Counterexample:** R07 (no presentation) does not enable `c`, but it is not a failure case.  

3. **Enable `d` (Video conferencing terminal)` if `remote_attendees` is true**  
   - **Applicability:** Required for remote participation.  
   - **Evidence:** All trajectories with `remote_attendees=true` (e.g., R02, R04, R05, R06, R08, R10, R13, R15, R18, R19, R20) enable `d`.  
   - **Unresolved:** R03 (remote_attendees=true, breakout_groups=true) enabled `d` but failed, possibly due to extra devices (e.g., `x`).  

4. **Enable `f` (Shared whiteboard link)` if `breakout_groups` is true**  
   - **Applicability:** Required for splitting into smaller groups.  
   - **Evidence:** Trajectories with `breakout_groups=true` (e.g., R03, R05, R06, R08, R10, R12, R16) enable `f`.  
   - **Counterexample:** R19 (breakout_groups=false) enabled `f` but failed, suggesting potential exceptions.  

**Unresolved Alternatives:**  
- **Device `e` (Lectern amplification):** Enabled in some training sessions (e.g., R01) but not others (e.g., R05). No clear rule linking it to attributes.  
- **Device `x` (Background music) and `y` (Decorative lights):** Enabled inconsistently; no consistent rule.  

**Final Recommendation:**  
Enable `a` and `b` always. For other devices, use the rules above. Avoid enabling `e`, `x`, or `y` unless explicitly required by the task. Verify the final on-list matches the required devices before calling `ready()`.