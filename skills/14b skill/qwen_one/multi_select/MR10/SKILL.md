

### Reusable Skill for Device Selection

#### Supported Rules
1. **Main Lighting (a)** is **always required** in all scenarios.  
   - *Evidence*: Enabled in all successful cases (e.g., R01, R02, R06, R12) and excluded in failed cases where it was missing (e.g., R14, R19).  

2. **Video Conferencing Terminal (d)** is **required if remote_attendees is true**.  
   - *Evidence*: Enabled in R01, R02, R10, R11, R15 (remote_attendees = true) and excluded in R06, R07, R09 (remote_attendees = false).  

3. **Projector (c)** is **required if presentation is true**.  
   - *Evidence*: Enabled in R06, R11, R14 (presentation = true) and excluded in R01, R02, R10 (presentation = false).  

4. **Lectern Amplification (e)** is **required if training is true**.  
   - *Evidence*: Enabled in R02, R12, R15 (training = true) and excluded in R01, R06, R10 (training = false).  

5. **Shared Whiteboard Link (f)** is **required if breakout_groups is true**.  
   - *Evidence*: Enabled in R02, R09, R10 (breakout_groups = true) and excluded in R01, R06, R12 (breakout_groups = false).  

#### Unresolved Alternatives
- **Door Occupancy Sign (b)**:  
  - *Ambiguity*: Enabled in cases with **large_meeting** (R01, R09) or **breakout_groups** (R02, R10), but also in R12 (no large_meeting or breakout_groups).  
  - *Counterexample*: R19 (large_meeting = true, breakout_groups = true) failed without enabling b.  
  - *Conclusion*: Likely required when **large_meeting** or **breakout_groups** is true, but exceptions exist (e.g., R19).  

#### Final Rule Summary
- **Always enable**: a (Main lighting).  
- **Enable if**:  
  - d (remote_attendees = true).  
  - c (presentation = true).  
  - e (training = true).  
  - f (breakout_groups = true).  
- **Enable b (Door occupancy sign)** if **large_meeting** or **breakout_groups** is true (with exceptions).  

#### Example Application
For a request:  
*"Small group. Everyone in person. Training session. No presentation. Breakout groups."*  
- Required devices: **a (lighting)**, **e (training)**, **f (breakout_groups)**.  
- Optional: **b (door sign)** if breakout_groups is true (though R18 shows it may not be strictly required).  

This rule set aligns with most successful trajectories and accounts for unresolved edge cases like b's conditional use.