

### Reusable Skill for Device Setup

**Rules and Applicability:**

1. **Always Enable Main Lighting (a) and Door Occupancy Sign (b):**  
   - These are **always required** regardless of other attributes.  
   - *Evidence:* All successful episodes (e.g., R02, R03, R04, R05, R12, R14, R18) enabled `a` and `b`. Failed episodes (e.g., R01, R07) that omitted these had errors.  

2. **Enable Projector (c) if Presentation is Planned:**  
   - Required when `presentation = true`.  
   - *Evidence:* R01 (presentation + remote), R03 (presentation + training), R05 (presentation + training), R17 (presentation + small group) all enabled `c`. Episodes without `presentation` (e.g., R02, R08) omitted `c`.  

3. **Enable Video Conferencing Terminal (d) if Remote Attendees are Present:**  
   - Required when `remote_attendees = true`.  
   - *Evidence:* R01 (remote + presentation), R02 (remote + training), R04 (remote + training), R14 (remote + breakout) enabled `d`. Episodes without remote attendees (e.g., R03, R12) omitted `d`.  

4. **Enable Shared Whiteboard Link (f) if Training and Breakout Groups are Both True:**  
   - Required when `training = true` **and** `breakout_groups = true`.  
   - *Evidence:* R02 (training + breakout) and R19 (training + breakout) enabled `f`. Episodes with training but no breakout (e.g., R03, R05) or breakout without training (e.g., R12) did not enable `f`.  

**Unresolved Alternatives:**  
- **Lectern Amplification (e):** Enabled in some training episodes (e.g., R04, R08) but not others (e.g., R02, R03). No clear pattern.  
- **Background Music (x):** Enabled in R01 (failed) and R03 (successful). No consistent rule for its use.  
- **Decorative Lights (y):** Only enabled in R09 (failed) and R10 (failed). No evidence of necessity.  

**Exclusion Rules:**  
- Avoid enabling `e`, `x`, or `y` unless explicitly required by the task (e.g., `e` may be needed for training with presentations, but this is unconfirmed).  

**Final Check:**  
Confirm the on-list contains exactly:  
- `a`, `b`,  
- `c` (if `presentation`),  
- `d` (if `remote_attendees`),  
- `f` (if `training` and `breakout_groups`).  

*Example:* For a large group with remote attendees, presentation, and no breakout groups:  
- Enable `a`, `b`, `c`, `d`.  
- Do not enable `f` (no breakout), `e`, `x`, or `y`.  

**Citations:**  
- R02, R03, R04, R05, R12, R14, R18 (successful episodes).  
- R01, R07, R10 (failed episodes with missing or extra devices).