

# Room Setup Skill for MR03

## Application Procedure
1. **Check Attributes**: Identify the current values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Apply Rules**: Execute device configuration based on the following conditional rules. Set each device to the target state one at a time.
3. **Call `ready()`**: Confirm readiness when all required devices are on and others are off. Use `ready()` only once, after all adjustments.

---

## Conditional Rules

### **Device a**
- **Always on** (R13, R02, R16, R17).  
- **Exception**: No exceptions noted. Always on regardless of attributes.

### **Device b**
- **Always on** (R13, R01, R02, R03, R04, R15, R16).  
- **Exception**: No exceptions noted. Always on regardless of attributes.

### **Device c**
- **On** if `training` is true (R03, R04, R06, R07, R08, R10, R12, R16).  
- **On** if `presentation` is true (R07, R16).  
- **Off** if `training` and `remote_attendees` are true (R15).  
- **Unresolved**: No rule specifies `c` when `presentation` is true but `training` is false.

### **Device d**
- **Off** if `large_meeting` is true (R09, R14, R17, R19).  
- **Off** if `breakout_groups` is true (R01, R02, R18, R19).  
- **On** if `large_meeting` and `remote_attendees` are true (R17).  
- **Unresolved**: Conflict between R09 (large_meeting → d off) and R17 (large_meeting + remote_attendees → d on).

### **Device e**
- **On** if `large_meeting` is true (R09, R17, R19).  
- **On** if `breakout_groups` is true (R02, R04, R15, R19).  
- **On** if `training` is true (R03, R04, R08).  
- **On** if `remote_attendees` is true (R06, R15).  
- **Unresolved**: No explicit rule for `e` when multiple attributes are true (e.g., `large_meeting` + `breakout_groups`).

### **Device f**
- **On** if `breakout_groups` is true and not (`remote_attendees` and `training` are true) (R01, R02, R03, R04, R15).  
- **Off** if `remote_attendees` and `training` are true (R15).  
- **Unresolved**: No rule specifies `f` when `breakout_groups` is true but `remote_attendees` or `training` is false.

### **Device x**
- **Off** if `remote_attendees` is true (R02, R06, R11, R12, R14, R19).  
- **Off** if `large_meeting` is true (R09, R14, R19).  
- **Unresolved**: No rule specifies `x` when neither `remote_attendees` nor `large_meeting` is true.

### **Device y**
- **On** if `large_meeting` is true and `breakout_groups` is false (R14).  
- **Off** if `large_meeting` and `breakout_groups` are both true (R19).  
- **Off** if `remote_attendees` is true (R11, R12, R14, R19).  
- **Unresolved**: No rule specifies `y` when `large_meeting` is true and `breakout_groups` is false but `remote_attendees` is true.

---

## Unresolved Cases

1. **Device d**: Conflicting rules between R09 (large_meeting → d off) and R17 (large_meeting + remote_attendees → d on).  
2. **Device e**: No explicit rule for `e` when multiple attributes are true (e.g., `large_meeting` + `breakout_groups`).  
3. **Device f**: No rule for `f` when `breakout_groups` is true but `remote_attendees` or `training` is false.  
4. **Device x**: No rule for `x` when neither `remote_attendees` nor `large_meeting` is true.  
5. **Device y**: No rule for `y` when `large_meeting` is true and `remote_attendees` is true but `breakout_groups` is false.  

---

## Notes
- **Always-on devices**: `a` and `b` are always on, regardless of attributes.  
- **Always-off devices**: `x` is off when `remote_attendees` or `large_meeting` is true.  
- **Policy limitations**: The rules are derived from observed cases and may not generalize to all attribute combinations.  
- **Task success**: If all required devices are on and others are off, call `ready()` to confirm readiness.  

--- 

This skill synthesizes the rules from all sources, prioritizing clarity and resolving conflicts where possible. Unresolved cases are explicitly noted for further validation.