

### Skill: Device Configuration Based on Meeting Attributes

**Supported Rules:**
1. **Main Lighting (a)**: Always required.  
   - *Applicability*: Enabled in all successful cases.  
   - *Unresolved*: R16 (large group, remote attendees, training, no presentation, no breakout groups) had a disabled, but outcome was false. May be required in all cases.

2. **Door Occupancy Sign (b)**: Always required.  
   - *Applicability*: Enabled in all successful cases except R15 (small group, training, presentation, no breakout groups).  
   - *Unresolved*: R15 had b disabled, leading to a false outcome. May be required in all cases.

3. **Projector (c)**: Always required.  
   - *Applicability*: Enabled in all successful cases.  
   - *Unresolved*: R06 (small group, regular meeting, no presentation, breakout groups) had c disabled, but outcome was false. May be required in all cases.

4. **Video Conferencing Terminal (d)**: Required if **remote_attendees** or **training** is true.  
   - *Applicability*: Enabled in R01–R03, R04–R05, R07–R09, R11–R14, R16–R17, R19–R20.  
   - *Counterexample*: R10 (training true, no remote attendees, breakout groups true) had d disabled, but outcome was true. May require additional conditions (e.g., breakout groups).

5. **Lectern Amplification (e)**: Required if **presentation** is true.  
   - *Applicability*: Enabled in R01–R03, R05–R07, R08–R09, R11–R13, R15–R19, R20.  
   - *Counterexample*: R20 (presentation true) had e disabled, but outcome was true. May require additional conditions (e.g., breakout groups).

6. **Shared Whiteboard Link (f)**: Required if **breakout_groups** is true.  
   - *Applicability*: Enabled in R01, R03, R05, R07, R09, R11, R14, R18, R19, R20.  
   - *Counterexample*: R02 (no breakout groups) had f disabled, but outcome was true. May require additional conditions (e.g., training).

**Unresolved Alternatives:**
- **Device d (Video Conferencing Terminal)**: May also depend on **breakout_groups** (e.g., R10 had d disabled despite breakout groups).  
- **Device e (Lectern Amplification)**: May depend on **breakout_groups** (e.g., R20 had e disabled despite presentation).  
- **Device f (Shared Whiteboard Link)**: May depend on **training** (e.g., R06 had f enabled despite no breakout groups).  

**Citations:**
- R01–R03, R07–R09, R11–R14, R16–R17, R19–R20: Enabled d when remote_attendees or training was true.  
- R10: Enabled d when training was true despite no remote attendees.  
- R20: Enabled f when presentation was true despite no breakout groups.  

**Conclusion:**  
The skill combines device requirements based on explicit attributes (e.g., remote_attendees, training, presentation, breakout_groups) and defaults to enabling core devices (a, b, c) in all cases. Unresolved cases involve overlapping conditions (e.g., breakout_groups influencing d or f).