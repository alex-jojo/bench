

### Reusable Skill for Device Selection

**Rules for Enabling Devices Based on Attributes:**

1. **Always Enable `a` (Main lighting) and `b` (Door occupancy sign)**  
   - These are mandatory for all bookings, regardless of other attributes.

2. **Enable `c` (Projector) if `presentation` is true.**  
   - Required for meetings with a planned presentation.

3. **Enable `d` (Video conferencing terminal) if `remote_attendees` is true or `presentation` is true.**  
   - Needed for remote participation or presentations.

4. **Enable `e` (Lectern amplification) if `training` is true.**  
   - Required for training sessions.

5. **Enable `f` (Shared whiteboard link) if `breakout_groups` is true.**  
   - Needed when attendees split into breakout groups.

**Unresolved Alternatives:**  
- **Device `y` (Decorative lights) and `x` (Background music):** No evidence supports their inclusion in any case. They are not required unless explicitly stated in the request (not observed in successful cases).  
- **Device `d` (Video conferencing terminal):** Confirmed as required for `remote_attendees` or `presentation`, but exceptions (e.g., R03) may involve other errors (e.g., enabling `y`).  

**Examples from Trajectory Evidence:**  
- **R01:** Enabled `a`, `b`, `c`, `d` (for `presentation` and `remote_attendees`). ✅ Success.  
- **R02:** Enabled `a`, `b`, `c`, `d`, `e`, `f` (for `training`, `breakout_groups`, `presentation`, `remote_attendees`). ✅ Success.  
- **R19:** Failed due to missing `a` and `b` (mandatory). ❌ Failure.  
- **R09:** Enabled `f` (incorrect for `breakout_groups` = false). ❌ Failure.  

**Action Plan:**  
- Always enable `a` and `b` first.  
- Check attributes to enable `c`, `d`, `e`, or `f` as per rules.  
- Avoid enabling `x`, `y`, or any other devices unless explicitly required by the request.  

**Final Check:**  
- Confirm the on-list contains exactly the required devices (`a`, `b`, and any conditionally enabled devices) before calling `ready()`.