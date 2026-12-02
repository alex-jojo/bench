

# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Analyze Booking Attributes**: Identify which of the five attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`) are true.
2. **Apply Conditional Rules**:
   - For each attribute combination, set devices **on** or **off** based on the rules below.
   - If no rule matches the current attribute set, leave devices in their initial state unless explicitly required by default rules (e.g., `presentation: true` → device `a` on).
3. **Call `ready()`** when all required devices are in the target state (no conflicting rules apply).

---

## Conditional Rules

### **Breakout Groups (breakout_groups: true)**
- **Devices On**: `a`, `b`, `d`  
- **Devices Off**: `x`, `y`  
  - *Evidence*: R01, R03, R04 (confirmed in multiple episodes).  
  - *Exception*: If `large_meeting: true`, also turn on `f` and turn off `c` (R05).  

### **Training (training: true)**
- **Devices On**: `a`, `b`  
  - *Evidence*: R06, R07, R12 (confirmed in episodes with `training: true`).  
  - *Exception*: If `breakout_groups: true`, also turn on `d` (R07, R13).  
  - *If `presentation: true`*, also turn on `c`, `d`, `e` (R12).  

### **Presentation (presentation: true)**
- **Devices On**: `a`  
  - *Evidence*: R09, R16 (confirmed in episodes with `presentation: true`).  
  - *If `remote_attendees: true`*, also turn on `b`, `c`, `d` (R16).  

### **Remote Attendees (remote_attendees: true)**
- **Devices On**: `b`, `d`  
  - *Evidence*: R14 (device `b` was required for `remote_attendees: true` and `large_meeting: true`).  
  - *If `training: true`*, also turn on `a`, `e` (R15).  

### **Large Meeting (large_meeting: true)**
- **Devices On**: `d`, `f`  
  - *Evidence*: R05 (confirmed with `breakout_groups: true`).  
  - *Devices Off*: `c` (R05).  

### **Combined Attributes**
- **`training: true` AND `breakout_groups: true`**:  
  - **On**: `a`, `b`, `d`  
  - **Off**: `c`, `e`, `f`, `y`  
  - *Evidence*: R07, R13 (task failure in R07 suggests `y` should be off).  

- **`presentation: true` AND `remote_attendees: true`**:  
  - **On**: `a`, `b`, `c`, `d`  
  - **Off**: `f`, `x`  
  - *Evidence*: R16 (task success confirmed).  

- **`presentation: true` AND `training: true`**:  
  - **On**: `a`, `b`, `c`, `d`, `e`  
  - *Evidence*: R12 (task success confirmed).  

- **`remote_attendees: true` AND `large_meeting: true`**:  
  - **On**: `b`  
  - *Evidence*: R14 (device `b` was required; turning it off caused failure).  

---

## Unresolved Cases
- **Device `e`**: No clear rule exists for its state under `training: true` or `large_meeting: true` (R15, R17).  
- **Device `f`**: Conflicting evidence—on in R05 (`large_meeting: true`), off in R12 (`presentation: true` and `training: true`).  
- **Device `y`**: Required off in R01, R03, R13, but no rule confirms its state when `remote_attendees: true` (R19).  
- **Interaction of `training` and `breakout_groups`**: Task failure in R07 suggests additional devices (e.g., `y`) may be required, but no definitive rule exists.  

---

## Default Behavior
- If no rule applies to the current attributes, **retain the initial state** of devices unless explicitly required by a default rule (e.g., `presentation: true` → `a` on).  
- **Never** modify devices not mentioned in the rules unless the task requires a full reset (e.g., all off).  

---

## Notes
- Conflicts between rules (e.g., `f` on/off) require further testing with additional episodes.  
- A failed task (e.g., R07, R19) may indicate missing rules or interactions between attributes not yet tested.