

```markdown
# Room Setup Skill for Booking Attributes

## Application Procedure

1. **Identify Booking Attributes**  
   Check the current booking for the status of the following attributes:  
   - `presentation` (true/false)  
   - `remote_attendees` (true/false)  
   - `training` (true/false)  
   - `large_meeting` (true/false)  
   - `breakout_groups` (true/false)  

2. **Apply Conditional Rules**  
   For each device, determine its required state (`on`/`off`) based on the observed rules below. Execute `set_device(device, on)` for changes, ensuring only one device is modified per step.  

3. **Finalize Setup**  
   When all required devices are in the correct state (and all others are off), call `ready()`.  

---

## Conditional Rules

### **Device a**
- **On** if:  
  - `training` is true (R01, R08, R11, R13, R20)  
  - `presentation` is true (R09, R12, R16, R17)  
  - `breakout_groups` is true (R01, R04, R08, R13, R19)  

### **Device b**
- **On** if:  
  - `large_meeting` is true (R02, R05, R08, R13, R20)  
  - `breakout_groups` is true (R01, R04, R08, R13, R19)  
  - `presentation` is true (R09, R12, R16, R17)  

### **Device c**
- **On** if:  
  - `training` is true (R02, R05, R12, R17)  
- **Off** if:  
  - `remote_attendees` is false (R07)  
  - `presentation` is true and `remote_attendees` is true (R16)  

### **Device d**
- **Off** if:  
  - `breakout_groups` is false (R02, R05)  
  - `remote_attendees` is false (R07)  
- **On** if:  
  - `large_meeting` is true (R05, R17)  

### **Device e**
- **On** if:  
  - `presentation` is true (R09, R12, R17)  
- **Off** if:  
  - `presentation` is true and `remote_attendees` is true (R16)  

### **Device f**
- **On** if:  
  - `large_meeting` is true (R05, R11, R13, R20)  
  - `breakout_groups` is true (R01, R04, R13)  
- **Off** if:  
  - `presentation` is true and `remote_attendees` is true (R16)  
  - `training` is true and `breakout_groups` is true (R19)  

### **Device x**
- **Off** if:  
  - `remote_attendees` is false (R02, R07)  
  - `breakout_groups` is false (R02)  
  - `presentation` is true and `remote_attendees` is true (R16)  

### **Device y**
- **Off** if:  
  - `remote_attendees` is true and `large_meeting` is true (R07)  
  - `training` is true and `breakout_groups` is true (R19)  
- **On** if:  
  - `large_meeting` is false and `breakout_groups` is true (R19)  

### **Device z** (not mentioned in any rule)  
- **Unresolved**: No evidence confirms its state under any attribute combination.  

---

## Unresolved Cases

1. **Device a**  
   - Unclear if it should remain on when `training` is true and `breakout_groups` is false (R02 vs. R08).  

2. **Device d**  
   - Ambiguous when `large_meeting` and `breakout_groups` are both true (R05 vs. R04).  

3. **Device f**  
   - Conflicting rules: `on` for `large_meeting` (R05) vs. `off` for `training` and `breakout_groups` (R19).  

4. **Device y**  
   - Unclear if it should be on when `remote_attendees` is true but `large_meeting` is false (R19 vs. R07).  

5. **Device z**  
   - No rules or observations in any source skill.  

6. **Multiple Attributes**  
   - When `presentation`, `remote_attendees`, `training`, and `large_meeting` are all true (R14), the required state of `c`, `e`, and `f` is unresolved.  

---

## Notes
- **Conflicts**: Rules for `device f` and `device y` depend on overlapping attributes (e.g., `training` and `breakout_groups`). Prioritize the most recent or highest-rewarded episode for resolution.  
- **Defaults**: If no rule applies, assume devices remain in their initial state unless a reward is earned for toggling.  
- **Validation**: Always confirm with `ready()` only when all device states align with the final on-list from a successful episode under the same attributes.  
```