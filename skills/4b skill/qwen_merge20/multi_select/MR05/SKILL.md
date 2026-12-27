

```markdown
# Skill: Device Selection for Booking

## Application Procedure

1. **Enable all fixed policy devices**:  
   - **b (Door occupancy sign)** is always required by the venue's fixed setup policy.

2. **Check attributes and enable conditional devices**:  
   - **If `large_meeting` is true**, enable **a (Main lighting)**.  
   - **If `breakout_groups` is true**, enable **f (Shared whiteboard link)**.  
   - **If `remote_attendees` is true**, enable **d (Video conferencing terminal)**.  
   - **If `training` is true**, enable **c (Projector)** and **e (Lectern amplification)**.  
   - **If `presentation` is true**, enable **c (Projector)**.  

3. **Confirm readiness**:  
   - After enabling all required devices, call `ready()` to finalize the booking.

---

## Conditional Rules

- **Device a (Main lighting)**: Required only if `large_meeting` is true.  
- **Device b (Door occupancy sign)**: Always required by fixed policy.  
- **Device c (Projector)**: Required if `presentation` is true or `training` is true.  
- **Device d (Video conferencing terminal)**: Required if `remote_attendees` is true.  
- **Device e (Lectern amplification)**: Required if `training` is true.  
- **Device f (Shared whiteboard link)**: Required if `breakout_groups` is true.  

**Note**: If multiple conditions apply (e.g., `training` and `presentation` are both true), **c** is enabled once, as it is required by both.  

---

## Resolved Cases

- **Training + Presentation**: Enable **c**, **e**, **f** (if breakout groups).  
- **Remote Attendees**: Enable **d**.  
- **Large Meeting**: Enable **a**.  
- **Breakout Groups**: Enable **f**.  
- **Fixed Policy**: **b** is always enabled.  

---

## Unresolved Cases

- **Device e (Lectern amplification)**: Required for `training`, but its necessity for non-presentation training is ambiguous.  
- **Device b (Door occupancy sign)**: Required by fixed policy, but its relevance to attributes like `large_meeting` or `breakout_groups` is untested.  
- **Devices x (Background music)** and **y (Decorative lights)**: Not explicitly required by any attribute or policy.  
- **Device a (Main lighting)**: Required for `large_meeting`, but its necessity for non-large meetings is not explicitly defined.  

---

## Policy Notes

- **Fixed Setup Policy**: Always requires **b**, even if not tied to attributes.  
- **Overlap in Requirements**: Devices like **c** may be required by multiple attributes (e.g., `training` and `presentation`).  
- **Failed Submissions**: Indicate missing or extra devices (e.g., **f** was missing in R01, leading to failure).  

---

## Final Check

- **All required devices must be enabled**.  
- **No extra devices** (e.g., **x**, **y**) should be included unless explicitly required.  
- **Call `ready()`** only after the on-list contains exactly the required devices.  
```