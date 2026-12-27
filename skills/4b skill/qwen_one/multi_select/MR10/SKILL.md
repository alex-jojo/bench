

**Skill: Determine Required Devices Based on Booking Attributes**  
**Rules:**  
1. **Always enable** `a` (Main lighting) and `b` (Door occupancy sign).  
2. **If `remote_attendees` is true**, enable `d` (Projector) and `f` (Shared whiteboard link).  
3. **If `training` is true**, enable `f` (Shared whiteboard link).  
4. **If `presentation` is true**, enable `d` (Projector) and either `c` (Lectern amplification) or `e` (Lectern amplification).  
5. **If `breakout_groups` is true**, enable `f` (Shared whiteboard link).  
6. **If `large_meeting` is true**, ensure `d` (Projector) is enabled.  

**Unresolved Cases:**  
- **Breakout groups** may not always require `f` if `presentation` is true and `d` is sufficient.  
- **Amplification** (`c` or `e`) is sometimes enabled in cases with `presentation` but not always, depending on the room setup.  

**Evidence from Trajectories:**  
- **R01 (Large, remote, no training, no presentation):** `a`, `b`, `d` (remote attendees → `d`).  
- **R02 (Small, remote, training):** `a`, `b`, `d`, `f` (training → `f`).  
- **R08 (Large, in-person, training, presentation):** `a`, `b`, `c`, `d`, `e` (presentation → `d`, `c/e`).  
- **R15 (Large, remote, presentation):** `a`, `b`, `d`, `e` (presentation → `d`, `e`).  

**Note:** This skill combines attributes to prioritize devices, but exceptions exist (e.g., R07). Always verify against the final on-list in the environment.