

# Room Setup Policy Skill

## Application Procedure
1. **Identify booking attributes** (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`).  
2. **Evaluate device states** based on the conditional rules below.  
3. **Set devices one at a time** using `set_device(device, on)`, checking `ok` status after each action.  
4. **Call `ready()`** when all required devices are on and others are off, or if the starting state already matches the target.  

---

## Conditional Rules

### **Breakout Groups (breakout_groups = true)**
- **Devices a and b must be on** (R01, R04, R05, R15).  
- **Devices d and x must be off** (R01, R05).  
- **Device f must be off** (R06, R15).  
- **Device c must be off** (R05, R15).  

**Exceptions**:  
- If `training = true` and `breakout_groups = true`, **device d must be on** (R04, R06).  
- If `presentation = true` and `breakout_groups = true`, **device y must be off** (R11).  

---

### **Training (training = true)**
- **Devices a, b, d must be on** (R04, R06, R15).  
- **Devices c and f must be off** (R06, R15).  
- **Device x must be off** (R06, R15).  

**Exceptions**:  
- If `training = true` and `remote_attendees = true`, **device e must be off** (R18).  

---

### **Presentation (presentation = true)**
- **Devices a, b, c, d, e must be on** (R12).  
- **Devices f and y must be off** (R12).  

**Exceptions**:  
- If `presentation = true` and `remote_attendees = true`, **device y must be on** (R14).  

---

### **Remote Attendees (remote_attendees = true)**
- **Device y must be on** (R14).  
- **Devices a and b must be on** (R18).  
- **Device e must be off** (R18).  

**Exceptions**:  
- If `remote_attendees = true` and `training = true`, **device c must be off** (R18).  

---

### **Large Meeting (large_meeting = true)**
- **Device c must be on** (R09).  
- **Device d must be on** (R09).  
- **Devices f and y must be off** (R09).  

**Exceptions**:  
- If `large_meeting = true` and `breakout_groups = true`, **device d must be on** (R04).  

---

### **Combined Attributes**
- **presentation = true and training = true**:  
  - Devices a, b, c, d, e must be on.  
  - Devices f, y must be off (R12).  

- **presentation = true and remote_attendees = true**:  
  - Devices a, b, c, d must be on.  
  - Devices f, x must be off (R16).  

- **training = true and breakout_groups = true**:  
  - Devices a, b, d must be on.  
  - Devices c, f, x must be off (R04, R06, R15).  

- **presentation = true, remote_attendees = true, large_meeting = true, breakout_groups = true**:  
  - Devices a, c, e must be on.  
  - Device x must be off (R10).  

---

## Unresolved Cases
1. **Device d's state**:  
   - Conflicting evidence exists (e.g., R01 requires d off, R04 requires d on under `training` + `breakout_groups`).  
   - Resolution depends on whether `large_meeting` or `training` takes precedence.  

2. **Device y**:  
   - Must be off under `breakout_groups` (R11) but on under `remote_attendees` (R14).  
   - No evidence resolves this conflict.  

3. **Device e**:  
   - Required off in `training` + `remote_attendees` (R18) but on in `presentation` + `remote_attendees` (R16).  
   - Further testing needed.  

4. **Device b**:  
   - Always on in some cases (R09) but not explicitly required in others (e.g., R01).  

---

## Notes
- **Single-episode rules** (e.g., R07, R17) are provisional and may not generalize.  
- **Device catalog dependencies**: Rules assume device roles (e.g., `a` = projector, `d` = lighting) but lack explicit definitions.  
- **Policy compliance**: Conflicts between rules are resolved by prioritizing attributes with direct evidence (e.g., `training` > `large_meeting` in R04).  

This skill is a synthesis of observed patterns and should be validated against new episodes.