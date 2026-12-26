

### Reusable Skill for Device Selection

**Rules and Applicability:**

1. **Always Enable Main Lighting (a) and Door Occupancy Sign (b):**  
   - **Evidence:** All successful episodes (e.g., R01, R02, R03, R04, R12, R16, R19, R20) included `a` and `b` in the final on-list. These devices appear to be universally required regardless of other attributes.

2. **Enable Video Conferencing Terminal (d) if Remote Attendees (remote_attendees = true):**  
   - **Evidence:** Episodes with remote attendees (R03, R04, R05, R11, R12, R13, R16, R19, R20) consistently enabled `d`. Episodes without remote attendees (e.g., R01, R02) did not.  
   - **Counterexample:** R05 enabled `d` but also `y` (decorative lights), which caused failure. This highlights that enabling `d` alone is insufficient without adhering to other rules.

3. **Enable Projector (c) if Presentation (presentation = true):**  
   - **Evidence:** Episodes with presentations (R03, R07, R14, R18, R19) enabled `c`. Episodes without presentations (e.g., R01, R02) did not.  
   - **Counterexample:** R18 enabled `c` for a regular meeting with a presentation, but also included `e` and `f`, which were unnecessary and caused failure.

4. **Enable Shared Whiteboard Link (f) if Breakout Groups (breakout_groups = true):**  
   - **Evidence:** Episodes with breakout groups (R01, R02, R12, R16) enabled `f`. Episodes without breakout groups (e.g., R04, R07) did not.  
   - **Counterexample:** R15 (breakout_groups = true) failed due to missing `f` and including `c` (projector) without a presentation.

**Unresolved Alternatives:**

- **Lectern Amplification (e):**  
  - Enabled in episodes with large groups (R04, R11, R14, R15) or training sessions (R04, R11), but not always required. For example, R19 (large group, presentation) succeeded without `e`, and R07 (training, presentation) succeeded without `e`. No clear rule links `e` to specific attributes.  
  - **Conclusion:** `e` is not required unless further evidence ties it to a specific condition.

- **Background Music (x) and Decorative Lights (y):**  
  - Enabled in failed episodes (R05, R09, R17, R18) but never in successful ones. These are likely unnecessary and should be excluded.

**Action Plan:**  
- **Always enable `a` and `b`.**  
- **Enable `d` if remote_attendees = true.**  
- **Enable `c` if presentation = true.**  
- **Enable `f` if breakout_groups = true.**  
- **Ignore `e`, `x`, and `y` unless explicitly required by additional rules (not observed in the data).**  

**Citations:**  
- **R01, R02, R03, R04, R12, R16, R19, R20** confirm universal use of `a` and `b`.  
- **R03, R04, R05, R11, R12, R13, R16, R19, R20** validate `d` for remote_attendees.  
- **R03, R07, R14, R18, R19** confirm `c` for presentations.  
- **R01, R02, R12, R16** validate `f` for breakout_groups.