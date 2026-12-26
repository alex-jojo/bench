

# Room Setup Skill for Booking Configuration

This skill defines device configuration rules based on booking attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`). Each device's state depends on up to two attributes, per the venue's policy.

---

## **Application Procedure**

1. **Evaluate Booking Attributes**: Check the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Apply Conditional Rules**: For each device, determine its required state (`on`/`off`) using the rules below.
3. **Adjust Devices**: Use `set_device(device, on)` to configure each device. Only one switch may be adjusted per call.
4. **Verify Completion**: Call `ready()` when all required devices are on and all others are off. Confirm the final `on-list` matches the target state.

---

## **Conditional Rules**

### **Device a**
- **On** if:  
  - `presentation` is **true** (R07, R13, R16, R17, R19, R20)  
  - `training` is **true** (R04, R08, R11, R12, R13, R19, R20)  
  - `breakout_groups` and `large_meeting` are both **true** (R03, R13)  

---

### **Device b**
- **On** if:  
  - `training` is **true** (R04, R08, R11, R12, R13, R19, R20)  
  - `breakout_groups` and `large_meeting` are both **true** (R03, R13)  

---

### **Device c**
- **On** if:  
  - `presentation` and `training` are both **true** (R12, R15, R20)  
  - `presentation`, `remote_attendees`, and `large_meeting` are all **true** (R17)  

---

### **Device d**
- **On** if:  
  - `presentation` and `remote_attendees` are both **true** (R16)  
  - `presentation`, `remote_attendees`, and `large_meeting` are all **true** (R17)  
- **Off** if:  
  - `breakout_groups` and `remote_attendees` are both **true** (R05)  
  - `remote_attendees` and `training` are both **true** (R11)  

---

### **Device e**
- **On** if:  
  - `breakout_groups` and `remote_attendees` are both **true** (R05)  
  - `presentation`, `remote_attendees`, and `large_meeting` are all **true** (R17)  
  - `remote_attendees` and `training` are both **true** (R11)  
  - `presentation`, `training`, and `breakout_groups` are all **true** (R18)  

---

### **Device f**
- **On** if:  
  - `breakout_groups` is **true** (R01, R02, R03, R05, R06, R13, R14, R18)  
- **Off** if:  
  - `presentation`, `remote_attendees`, and `training` are all **true** (R07)  
  - `presentation`, `training`, and `breakout_groups` are all **true** (R18)  

> ⚠️ **Conflict Note**: `breakout_groups` and `presentation`/`training` combinations may require `f` to be both **on** and **off**. Further data is needed to resolve precedence.

---

### **Device x**
- **Off** if:  
  - `breakout_groups` is **true** (R06, R15, R16)  
  - `remote_attendees` and `large_meeting` are both **true** (R15)  
- **On** if:  
  - `remote_attendees` and `large_meeting` are both **true** (R10)  

> ⚠️ **Conflict Note**: `x` is **on** in R10 but **off** in R15 under similar conditions. Attribute precedence is unresolved.

---

### **Device y**
- **Off** if:  
  - `breakout_groups` is **true** (R06)  
  - `remote_attendees` and `training` are both **true** (R11)  
  - `presentation`, `remote_attendees`, `training`, and `large_meeting` are all **true** (R15)  
  - `presentation` and `remote_attendees` are both **true** (R16)  

---

## **Unresolved Cases**

1. **Device f**: Conflicting rules when `breakout_groups` is **true** and `presentation`/`training` are also **true**. No evidence clarifies precedence.
2. **Device x**: Conflicting rules when `remote_attendees` and `large_meeting` are **true** (R10 says **on**, R15 says **off**).
3. **Devices d, e, g, h, etc.**: No evidence confirms their role in scenarios with `large_meeting` or `breakout_groups` alone.
4. **Always-on Devices**: Some devices (e.g., `b`, `d`, `f`) may be baseline essentials, but this is not explicitly tested.

---

## **Example Execution**

**Booking Attributes**:  
- `presentation: true`  
- `remote_attendees: true`  
- `training: true`  
- `large_meeting: true`  
- `breakout_groups: false`  

**Steps**:  
1. Turn **on** devices `a`, `b`, `c`, `d`, `e` (based on `presentation`, `remote_attendees`, `training`).  
2. Turn **off** device `x` (due to `presentation` and `remote_attendees`).  
3. Confirm `f` is **off** (due to `presentation`, `remote_attendees`, `training`).  
4. Call `ready()` if final `on-list` is `["a", "b", "c", "d", "e"]`.  

> ⚠️ **Note**: If `task_success` is **false**, re-evaluate device `f` or `x` based on unresolved conflicts.