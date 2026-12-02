

### Reusable Skill for Room Setup

**Supported Rules and Applicability:**

1. **Always Turn On Devices `a` and `b`:**  
   - **Evidence:** Devices `a` and `b` are consistently on in all successful episodes (e.g., R01, R05, R08, R12, R13, R16, R17, R20).  
   - **Counterexample:** None found. Even in episodes where `a` or `b` were initially off (e.g., R02), they were turned on in successful cases.  

2. **Turn On Device `f` When `breakout_groups` is True:**  
   - **Evidence:** In successful episodes with `breakout_groups: true` (R01, R05, R13, R19, R20), `f` was always on.  
   - **Counterexample:** In R02 (task failed), `f` was on, but other factors (e.g., incorrect state of `c`, `e`) may have caused the failure.  

3. **Turn On Devices `d` and `e` When `remote_attendees` or `large_meeting` is True:**  
   - **Evidence:** In successful episodes with `remote_attendees: true` (R05, R08, R16, R17) or `large_meeting: true` (R05, R08, R17), `d` and `e` were on.  
   - **Counterexample:** In R02 (task failed), `d` and `e` were on, but `c` was incorrectly turned on.  

4. **Turn On Device `c` When `training: true` and `breakout_groups: false`:**  
   - **Evidence:** In R12 (training: true, breakout: false) and R13 (training: true, breakout: true), `c` was on in R12 (task success) but not in R04 (training: true, breakout: true, task success).  
   - **Unresolved Alternative:** `c` may not be strictly required when `training: true` and `breakout_groups: true` (e.g., R04, R03).  

**Unresolved Cases:**  
- The role of `training` in requiring `c` is ambiguous. While `c` was on in some successful cases (R12, R13), it was not required in others (R04, R03).  
- The necessity of `y` or `x` is unclear; they were often turned off in successful cases (e.g., R01, R05, R16).  

**Action Plan:**  
- Always set `a` and `b` to `on`.  
- If `breakout_groups: true`, ensure `f` is `on`.  
- If `remote_attendees: true` or `large_meeting: true`, ensure `d` and `e` are `on`.  
- If `training: true` and `breakout_groups: false`, ensure `c` is `on`.  
- Turn off any other devices (`x`, `y`, `c` if not required) to avoid conflicts.  

**Citations:**  
- R01, R05, R08, R12, R13, R16, R17, R20 (devices `a`, `b`, `f`, `d`, `e`).  
- R02, R04 (ambiguity in `c` and `x`).  
- R11, R14 (unresolved device states).