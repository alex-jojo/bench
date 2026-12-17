

### Skill: Device Enablement Rules Based on Meeting Attributes

**Supported Rules:**
1. **Always Required:**  
   - **Device 'a' (Main lighting)** and **'b' (Door occupancy sign)** are always enabled, regardless of other attributes.  
   - *Evidence:* All successful episodes (R01–R20) enable 'a' and 'b' without exception.

2. **Conditional Requirements:**  
   - **Device 'c' (Projector):** Enabled if **presentation is true**.  
     - *Evidence:* Enabled in R03, R05, R07, R11, R13, R15, R18, R19, R20 (all with `presentation = true`).  
     - *Counterexample:* R04 (no presentation) does not enable 'c'.  
   - **Device 'd' (Video conferencing terminal):** Enabled if **remote_attendees is true** or **breakout_groups is true**.  
     - *Evidence:* Enabled in R03 (remote_attendees = true), R04 (remote_attendees = true), R05 (remote_attendees = true), R06 (remote_attendees = true), R08 (breakout_groups = true), R12 (remote_attendees = true), R16 (remote_attendees = true), R19 (remote_attendees = true), R20 (remote_attendees = true).  
     - *Unresolved:* R01 (breakout_groups = true, remote_attendees = false) does not enable 'd', despite matching the condition.  
   - **Device 'f' (Shared whiteboard link):** Enabled if **presentation is true** or **breakout_groups is true**.  
     - *Evidence:* Enabled in R01 (breakout_groups = true), R02 (breakout_groups = true), R03 (presentation = true), R05 (presentation = true), R07 (presentation = true), R08 (breakout_groups = true), R10 (breakout_groups = true), R12 (breakout_groups = true), R13 (breakout_groups = true), R15 (breakout_groups = true), R16 (breakout_groups = true), R17 (breakout_groups = true), R18 (breakout_groups = true), R19 (breakout_groups = true), R20 (breakout_groups = true).  
     - *Counterexample:* R04 (no presentation, breakout_groups = false) does not enable 'f'.  

**Unresolved Cases:**  
- **Device 'd' in R01:** Despite `breakout_groups = true`, 'd' is not enabled.  
- **Device 'e' (Lectern amplification):** Enabled inconsistently (e.g., R04, R07, R11) without clear rules.  
- **Device 'x' (Background music) and 'y' (Decorative lights):** Not required in any successful episode.  

**Action Plan:**  
- Always enable 'a' and 'b'.  
- Enable 'c' if `presentation = true`.  
- Enable 'd' if `remote_attendees = true` or `breakout_groups = true`.  
- Enable 'f' if `presentation = true` or `breakout_groups = true`.  
- Avoid enabling 'e', 'x', or 'y' unless explicitly required by future evidence.  

**Note:** The rules for 'd' and 'f' may require refinement if exceptions like R01 persist.