---
name: multi-select-mr11-r02
description: |
  Provisional Skill for Device Configuration
---

### Provisional Skill for Device Configuration

**Supported Rules Based on Observations (Trajectory R02):**

1. **Projector (c)** is required when **presentation** is true.  
   - *Evidence:* Enabled in R02 where `presentation: true`.  
   - *Unresolved:* No exclusion of other scenarios (e.g., non-presentations).

2. **Video Conferencing Terminal (d)** is required when **remote_attendees** is true.  
   - *Evidence:* Enabled in R02 where `remote_attendees: true`.  
   - *Unresolved:* No exclusion of other scenarios (e.g., non-remote meetings).

3. **Lectern Amplification (e)** is required when **presentation** is true.  
   - *Evidence:* Enabled in R02 where `presentation: true`.  
   - *Unresolved:* No exclusion of other scenarios (e.g., non-presentations).

4. **Door Occupancy Sign (b)** is required when **large_meeting** is true.  
   - *Evidence:* Enabled in R02 where `large_meeting: true`.  
   - *Unresolved:* No exclusion of other scenarios (e.g., small meetings).

5. **Main Lighting (a)** is required when **large_meeting** is true.  
   - *Evidence:* Enabled in R02 where `large_meeting: true`.  
   - *Unresolved:* No exclusion of other scenarios (e.g., small meetings).

---

**Unresolved Alternatives:**  
- The evidence does not rule out other combinations (e.g., lighting or occupancy signs for non-large meetings).  
- No direct link was observed between **breakout_groups** or **training** and any device in this case.  
- **Shared Whiteboard (f)**, **Background Music (x)**, or **Decorative Lights (y)** were not enabled, but this does not confirm they are never required.  

**Applicability:**  
- Apply the above rules when their respective attributes are true.  
- Avoid assuming device necessity based solely on device names (e.g., "lighting" ≠ automatic requirement).  

**Note:** This skill reflects patterns from one successful episode. Further evidence is needed to generalize rules.
