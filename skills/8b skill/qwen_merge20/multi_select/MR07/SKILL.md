

```markdown
# Room Setup Skill for MR07

## Application Procedure
1. **Check all booking attributes** (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`).
2. **Evaluate each device** based on the policy:  
   - Devices are required **on** if their conditions are met.  
   - Devices are required **off** if their conditions are met.  
   - If a device is already in the correct state, skip it.  
3. **Set switches one at a time** using `set_device(device, on)` and verify the updated `on` list.  
4. **Call `ready()`** only when all required devices are on and all others are off.  

---

## Conditional Rules

### **Device a**  
- **On** if:  
  - `large_meeting` is true **and** `breakout_groups` is true (R04, R16, R17).  
- **Off** if:  
  - No applicable conditions (default state).  

### **Device b**  
- **On** if:  
  - `breakout_groups` is true (R01, R04, R16, R17).  
  - `large_meeting` is true (R02, R09, R10, R17).  
- **Off** if:  
  - `breakout_groups` is false **and** `large_meeting` is false (R08).  

### **Device c**  
- **On** if:  
  - `training` is true (R07, R12, R13).  
  - `presentation` is true (R13).  
- **Off** if:  
  - No applicable conditions (default state).  

### **Device d**  
- **On** if:  
  - `large_meeting` is true (R02, R09, R10, R17).  
- **Off** if:  
  - `breakout_groups` is false (R08).  

### **Device e**  
- **On** if:  
  - `training` is true (R02, R12, R13, R19).  
  - `presentation` is true (R13).  
  - `breakout_groups` is true (R04, R13).  
- **Off** if:  
  - No applicable conditions (default state).  

### **Device f**  
- **On** if:  
  - `training` is true (R02, R06, R13, R19).  
  - `breakout_groups` is true (R01, R04, R13).  
  - `large_meeting` is true (R02, R06, R10).  
- **Off** if:  
  - `breakout_groups` is false **and** `large_meeting` is false (R08).  

### **Device x**  
- **On** if:  
  - `training` is true **and** `breakout_groups` is true (R06).  
- **Off** if:  
  - `breakout_groups` is false (R08, R13).  

### **Device y**  
- **On** if:  
  - `remote_attendees` is true (R07, R13).  
- **Off** if:  
  - `remote_attendees` is false (R08, R13).  

---

## Unresolved Cases

1. **Device d** conflict:  
   - If `large_meeting` is true **and** `breakout_groups` is false, is `d` required to be on (R02, R09) or off (R08)?  
   - **Uncertainty**: No explicit precedence is defined in the policy.  

2. **Device f** ambiguity:  
   - In R03, `large_meeting` and `breakout_groups` are true, but `f` was left on despite task failure.  
   - **Uncertainty**: Is `f` required to be on or off in this scenario?  

3. **Device a** and **d** for large meetings:  
   - R10 shows `d` remains on for large meetings, but its state is unresolved.  
   - **Uncertainty**: Are `a` and `d` required for large meetings regardless of other attributes?  

4. **Device y** for remote attendees:  
   - R11 and R13 show `y` is off when `remote_attendees` is false, but its role for remote attendees is untested.  
   - **Uncertainty**: Is `y` required to be on for remote attendees?  

5. **Device c** for training:  
   - R12 and R13 show `c` is on for training, but its necessity is not explicitly tied to training alone.  
   - **Uncertainty**: Could `c` be required for other attributes (e.g., `presentation`)?  

---

## Notes
- **Policy**: Evaluate each device independently based on its conditions.  
- **Exceptions**: Some rules (e.g., `f` for breakout groups) are specific to observed cases and cannot be generalized.  
- **Completion**: Call `ready()` only after verifying all required devices are on and others are off.  
```