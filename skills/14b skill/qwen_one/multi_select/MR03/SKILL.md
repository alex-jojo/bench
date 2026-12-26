

### Reusable Skill for Device Configuration

#### **Supported Rules**
1. **Always Enable Main Lighting (a) and Door Occupancy Sign (b)**  
   - These devices are required in all successful cases, regardless of other attributes.

2. **Enable Video Conferencing Terminal (d) if Remote Attendees or Training is True**  
   - `d` is required when `remote_attendees = true` (for remote access) or `training = true` (for training sessions).  
   - Example: R02 (remote_attendees = true) and R03 (training = true) both enabled `d`.

3. **Enable Projector (c) and Lectern Amplification (e) if Presentation is True**  
   - `c` and `e` are required for presentations.  
   - Example: R01 (presentation = true) enabled both `c` and `e`.  
   - **Counterexample**: R03 (presentation = true) succeeded without `e`, suggesting this rule might not be absolute. However, `e` was enabled in other successful cases (e.g., R01, R20), so it is likely required for presentations.

4. **Enable Shared Whiteboard Link (f) if Breakout Groups is True**  
   - `f` is required when `breakout_groups = true`.  
   - Example: R03 (breakout_groups = true) enabled `f`, as did R04 and R05.

---

#### **Unresolved Cases**
- **Lectern Amplification (e)**: While enabled in R01 (presentation = true), it was **not** required in R03 (presentation = true, training = true, breakout_groups = true), where the task succeeded. This suggests `e` may not be universally required for presentations, but its inclusion in most successful cases implies it is often needed. Further data is needed to resolve this ambiguity.

---

#### **Application Example**
For a request with:  
- `presentation = true`,  
- `remote_attendees = false`,  
- `training = false`,  
- `large_meeting = false`,  
- `breakout_groups = false`,  

**Required Devices**:  
- Always: `a`, `b`  
- Presentation: `c`, `e`  
- No remote/training: `d` not required  
- No breakout: `f` not required  

**Final On-List**: `["a", "b", "c", "e"]`  

---

#### **Citations**
- **Rule 1 (a, b always)**: R01, R03, R06, R11, R13, R15, R16, R20.  
- **Rule 2 (d for remote/training)**: R02 (remote), R03 (training), R04 (training), R05 (remote + training), R06 (remote + training).  
- **Rule 3 (c, e for presentation)**: R01, R06, R16, R20.  
- **Rule 4 (f for breakout)**: R03, R04, R05, R13.  
- **Unresolved (e in R03)**: R03 succeeded without `e` despite `presentation = true`.