

# Skill: Device Enablement for Meeting Configurations

## Application Procedure
1. **Analyze attributes**: Evaluate `large_meeting`, `remote_attendees`, `training`, `breakout_groups`, and `presentation` values.
2. **Enable devices**: Use the conditional rules below to determine required devices.
3. **Confirm readiness**: Call `ready()` once all required devices are enabled. A successful final on-list confirms correctness.

---

## Conditional Rules

### **Main Lighting (a)**  
- **Always required** for:
  - `training = true` (R02, R12, R15, R16, R18)
  - `large_meeting = true` (R01, R04, R06, R09, R10, R13, R17)
  - `presentation = true` (R11, R16, R17)
- **Exception**: May be excluded in small meetings without training or presentations (R05, R14).

### **Door Occupancy Sign (b)**  
- **Required when**:
  - `large_meeting = true` (R01, R04, R06, R09, R10, R13, R17)
  - `training = true` (R02, R12, R15, R16, R18)
  - `remote_attendees = true` (R02, R03, R07, R11, R15, R16, R17)
- **Exception**: Not required for small meetings without remote attendees (R05, R14).

### **Video Conferencing Terminal (d)**  
- **Required when**:
  - `remote_attendees = true` (R01, R02, R03, R07, R11, R15, R16, R17)
  - `training = true` and `presentation = true` (R13, R16)
  - `large_meeting = true` and `breakout_groups = true` (R10)
- **Exception**: Not required for in-person-only meetings (R04, R14, R18).

### **Projector (c)**  
- **Required when**:
  - `presentation = true` (R03, R11, R13, R16, R20)
  - `training = true` and `presentation = true` (R13, R16)
- **Exception**: Not required for meetings without presentations (R01, R04, R05, R14, R18).

### **Lectern Amplification (e)**  
- **Required when**:
  - `training = true` (R02, R12, R15, R16, R17)
  - `presentation = true` (R13, R16)
- **Exception**: Not required for meetings without training or presentations (R01, R04, R05, R14).

### **Shared Whiteboard Link (f)**  
- **Required when**:
  - `breakout_groups = true` (R02, R05, R09, R10, R13, R18, R19)
  - `training = true` and `breakout_groups = true` (R02, R13)
- **Exception**: Not required for meetings without breakout groups (R01, R03, R04, R06, R14).

### **Background Music (x)** and **Decorative Lights (y)**  
- **Never required** in any observed case. Excluded in all trajectories (R03, R04, R05, R08, R14, R16, R19).

---

## Unresolved Cases

### **Device b (Door Occupancy Sign)**  
- **Conflict**: Enabled in R04 (large_meeting = true, remote_attendees = false) but not required, suggesting context-dependent rules.  
- **Uncertainty**: Whether `b` is always required for large meetings or only under specific conditions (e.g., training).

### **Device d (Video Conferencing Terminal)**  
- **Conflict**: Enabled in R04 (remote_attendees = false) but not required, contradicting its dependency on `remote_attendees`.  
- **Uncertainty**: Whether `d` is required for training sessions regardless of remote attendance (R13, R16).

### **Device c (Projector)**  
- **Conflict**: Enabled in R04 (presentation = true) but not required, suggesting it may be optional for presentations.  
- **Uncertainty**: Whether `c` is always required for presentations or depends on other factors (e.g., `training`).

### **Device f (Shared Whiteboard Link)**  
- **Conflict**: Enabled in R19 (breakout_groups = true) but not required, suggesting it may be optional for breakout groups.  
- **Uncertainty**: Whether `f` is always required for breakout groups or depends on other attributes (e.g., `training`).

---

## Excluded Possibilities

- **Device x (Background Music)** and **y (Decorative Lights)**: Never required in any scenario.  
- **Device e (Lectern Amplification)**: Not required for small meetings without training or presentations (R05, R14).  
- **Device d (Video Conferencing Terminal)**: Not required for in-person-only meetings (R04, R14, R18).  

---

## Notes

- **Policy**: Devices are required based on attributes, not names.  
- **Generalization**: Rules apply to specific attribute combinations. Avoid assuming requirements based on device names alone.  
- **Exceptions**: Historical records show that enabling unnecessary devices (e.g., `x`, `y`) causes task failure.  

--- 

This skill synthesizes all source rules into executable conditions while preserving exceptions and unresolved conflicts.