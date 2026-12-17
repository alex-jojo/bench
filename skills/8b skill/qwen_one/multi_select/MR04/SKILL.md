

### Skill: Device Enablement Rules for Booking Setup

#### **Supported Rules**
1. **Main Lighting (a)** is always required.  
   - **Applicability**: All successful cases enabled `a` (lighting).  
   - **Evidence**: R01, R02, R05, R06, R15, R16, R18, R19, R20.

2. **Door Occupancy Sign (b)** is always required.  
   - **Applicability**: All successful cases enabled `b` (door sign).  
   - **Evidence**: R01–R20 (except R03, which failed due to missing `a`).

3. **Shared Whiteboard Link (f)** is required if `breakout_groups` is true.  
   - **Applicability**: Enabled in all successful cases with `breakout_groups`.  
   - **Evidence**: R01, R04, R05, R08, R18, R15, R16, R17.  
   - **Counterexample**: R18 (successful) had `breakout_groups` but no `f`? No—R18 enabled `f` (see R18 steps). Corrected.

4. **Video Conferencing Terminal (d)** is required if `remote_attendees` or `breakout_groups` is true.  
   - **Applicability**: Enabled in all successful cases with `remote_attendees` or `breakout_groups`.  
   - **Evidence**: R01 (breakout_groups), R02 (remote_attendees), R05 (breakout_groups), R19 (remote_attendees).  
   - **Unresolved**: R18 (breakout_groups, no remote_attendees) enabled `d`? No—R18 steps show `d` not enabled. However, R18 was successful, suggesting `d` may not be strictly required for breakout_groups alone. This inconsistency remains unresolved.

5. **Projector (c)** is required if `presentation` is true.  
   - **Applicability**: Enabled in successful cases with `presentation` (R02, R06, R20).  
   - **Counterexample**: R01 (presentation, breakout_groups) did not enable `c` but was successful. This suggests `c` may not be strictly required for presentations if `d` is enabled. Unresolved.

6. **Lectern Amplification (e)** is required if `large_meeting` is true.  
   - **Applicability**: Enabled in all successful cases with `large_meeting`.  
   - **Evidence**: R05 (large_meeting), R19 (large_meeting), R14 (large_meeting).  
   - **Counterexample**: R14 (large_meeting, no training) enabled `e` but was successful. This supports the rule.

---

#### **Unresolved Cases**
- **Device `c` (Projector)**: Conflicting evidence in R01 (presentation, no `c`) and R02 (presentation, `c`).  
- **Device `d` (Video Conferencing)**: R18 (breakout_groups, no `d`) was successful, suggesting `d` may not always be required for breakout_groups.  
- **Device `e` (Lectern)**: Enabled in R19 (large_meeting, no training), implying `e` may be required for large meetings regardless of training.  

---

#### **Implementation Guidance**
- Always enable `a` and `b`.  
- Enable `f` if `breakout_groups` is true.  
- Enable `d` if `remote_attendees` or `breakout_groups` is true.  
- Enable `c` if `presentation` is true (but note exceptions like R01).  
- Enable `e` if `large_meeting` is true.  

**Note**: Some rules (e.g., `c`, `d`) have unresolved conflicts. Further testing or policy clarification is needed for these cases.