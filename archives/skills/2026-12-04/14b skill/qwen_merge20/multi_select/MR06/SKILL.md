

# Room Setup Skill for MR06

## Application Procedure

1. **Evaluate Booking Attributes**  
   Determine the truth values of the five attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.

2. **Set Devices Based on Attributes**  
   For each device, apply the rules below to determine whether it should be **on** or **off** in the final state.

3. **Execute Device Changes**  
   Use `set_device(device, on)` to adjust devices one at a time. Verify the updated state via `on` in the response.

4. **Confirm Readiness**  
   Once all required devices are in the correct state, call `ready()` to finalize the setup.

---

## Conditional Rules

### **Breakout Groups (breakout_groups: true)**  
- **Devices a, b, d, f** must be **on**.  
- **Devices c, x, y** must be **off**.  
  *Evidence: R01, R05, R11, R15*  

### **Presentation (presentation: true)**  
- **Device e** must be **on**.  
  *Evidence: R03*  
- If **remote_attendees: true**, **devices a, b, c, d** must be **on**, and **devices f, x** must be **off**.  
  *Evidence: R16*  
- If **training: true**, **devices a, b, c, e** must be **on**, and **devices f, y** must be **off**.  
  *Evidence: R12*  

### **Training (training: true)**  
- If **large_meeting: true**, **devices a, b, c, e** must be **on**, and **device y** must be **off**.  
  *Evidence: R07, R12*  
- If **remote_attendees: true**, **device d** must be **off**.  
  *Evidence: R10*  

### **Large Meeting (large_meeting: true)**  
- If **breakout_groups: true**, **devices a, b, c, e, f** must be **on**, and **devices d, y** must be **off**.  
  *Evidence: R13*  
- If **training: true**, **devices a, b, c, e** must be **on**, and **device y** must be **off**.  
  *Evidence: R07*  

### **Remote Attendees (remote_attendees: true)**  
- If **large_meeting: true**, **device a** must be **on**, and **devices c, e** must be **off**.  
  *Evidence: R18*  
- If **presentation: true**, **devices a, b, c, d** must be **on**, and **devices f, x** must be **off**.  
  *Evidence: R16*  

### **General Always-On Devices**  
- **Devices a and b** remain **on** in most scenarios (e.g., breakout groups, training, large meetings).  
  *Evidence: R01, R04, R08*  

### **General Always-Off Devices**  
- **Device y** is **off** in training, breakout groups, and large meetings.  
  *Evidence: R07, R12, R13*  

---

## Unresolved Cases

- **Device e** is **on** when `presentation: true` (R03), but its state when `training: true` or `remote_attendees: true` is unclear.  
- **Device f** is **on** in breakout groups (R05) but **off** in training with remote attendees (R10). The dependency on attribute combinations is unresolved.  
- **Device x** is **off** in breakout groups (R01), but its role in other configurations (e.g., `large_meeting: true`) is untested.  

---

## Notes

- This skill is derived from 20 historical episodes and reflects the most consistent patterns in the data.  
- Conflicts in rules (e.g., `f` being on/off in different scenarios) are resolved by prioritizing the attribute combinations explicitly tested in the data.  
- Always verify device states with `ready()` after adjustments, even if the initial state appears correct.