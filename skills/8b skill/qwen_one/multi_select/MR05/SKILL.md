

### Skill: Device Enablement Rules for Meeting Setup

**Supported Rules**  
1. **Main Lighting (a)** is always required.  
   - *Applicability*: All meetings, regardless of attributes.  
   - *Evidence*: Enabled in all successful trajectories (R02, R04, R05, R07, R08, R09, R14, R15, R17, R19).  

2. **Door Occupancy Sign (b)** is required if:  
   - `remote_attendees` is true **or** `large_meeting` is true.  
   - *Evidence*: Enabled in R01 (large_meeting), R02 (large_meeting), R04 (large_meeting), R05 (remote_attendees), R07 (remote_attendees), R08 (remote_attendees), R09 (remote_attendees), R14 (large_meeting), R15 (remote_attendees), R17 (remote_attendees).  
   - *Counterexample*: R10 (small group, no remote_attendees) failed due to missing `f` (breakout_groups), not `b`.  

3. **Projector (c)** is required if `presentation` is true.  
   - *Evidence*: Enabled in R02 (presentation), R04 (presentation), R07 (presentation), R08 (presentation), R09 (presentation), R17 (presentation).  
   - *Counterexample*: R01 (no presentation) did not require `c`.  

4. **Video Conferencing Terminal (d)** is required if `remote_attendees` is true.  
   - *Evidence*: Enabled in R05 (remote_attendees), R07 (remote_attendees), R12 (remote_attendees), R16 (remote_attendees), R17 (remote_attendees), R20 (remote_attendees).  
   - *Counterexample*: R02 (no remote_attendees) did not require `d`.  

5. **Lectern Amplification (e)** is required if `training` is true.  
   - *Evidence*: Enabled in R03 (training), R14 (training), R15 (training), R17 (training), R18 (training), R19 (training).  
   - *Counterexample*: R01 (no training) did not require `e`.  

6. **Shared Whiteboard Link (f)** is required if `breakout_groups` is true.  
   - *Evidence*: Enabled in R10 (breakout_groups), R11 (breakout_groups), R16 (breakout_groups), R17 (breakout_groups), R20 (breakout_groups).  
   - *Counterexample*: R01 (breakout_groups) failed due to missing `f`, not `d` or `x`.  

**Unresolved Cases**  
- **Background Music (x)** and **Decorative Lights (y)**: Not consistently required.  
  - *Observation*: Enabled in R01, R03, R11, R12, R13, R20 (no clear pattern).  
  - *Action*: Exclude from rules unless further evidence links them to specific attributes.  

**Implementation**  
Enable devices based on the above rules, confirming with `ready()` once all required devices are on. Avoid enabling unnecessary devices (e.g., `x`, `y`) unless explicitly required by future evidence.