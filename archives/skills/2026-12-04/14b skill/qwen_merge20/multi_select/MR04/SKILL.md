

# Unified Room Setup Skill for Instance MR04

## Application Procedure
1. **Assess Booking Attributes**  
   Evaluate the current booking's attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.

2. **Determine Required Device States**  
   Use the conditional rules below to identify which devices must be **on** or **off** based on the booking attributes.

3. **Execute Device Changes**  
   Use `set_device(device, on)` to adjust switches to their target states. Only one device can be adjusted per action.

4. **Verify Completion**  
   Call `ready()` **only when** all required devices are on and all others are off. If the initial state matches the target, call `ready()` immediately.

---

## Conditional Rules

### **Breakout Groups (`breakout_groups = true`)**  
- **On**:  
  - `f` (required for breakout groups)  
  - `a` (required for breakout groups with remote attendees or training)  
  - `b` (required for breakout groups with remote attendees or training)  
  - `d` (required for breakout groups with large meetings or remote attendees)  
  - `e` (required for breakout groups with training or large meetings)  
- **Off**:  
  - `x` (always off when breakout groups are active)  
  - `y` (off when breakout groups are active, unless remote attendees are present)  
  - `c` (off when breakout groups are active, unless training is also true)  

### **Remote Attendees (`remote_attendees = true`)**  
- **On**:  
  - `a`, `b`, `d`, `e` (required for remote attendees with breakout groups or large meetings)  
  - `c` (on for remote attendees if training is also true)  
- **Off**:  
  - `x`, `y` (off for remote attendees unless training is true)  

### **Training (`training = true`)**  
- **On**:  
  - `a`, `b`, `d`, `f` (required for training with breakout groups or large meetings)  
  - `e` (on for training with breakout groups or large meetings)  
- **Off**:  
  - `x`, `y` (off for training unless remote attendees are also true)  

### **Large Meeting (`large_meeting = true`)**  
- **On**:  
  - `a`, `b`, `d`, `e`, `f` (required for large meetings with breakout groups or training)  
  - `c` (on for large meetings with training or remote attendees)  
- **Off**:  
  - `x`, `y` (off for large meetings unless breakout groups are also true)  

### **Presentation (`presentation = true`)**  
- **On**:  
  - `a`, `b`, `e` (required for presentations with large meetings)  
  - `c` (on for presentations with remote attendees or training)  
- **Off**:  
  - `d`, `x` (off for presentations unless remote attendees or training are also true)  

---

## Unresolved Cases

1. **Device `f`**  
   - **Uncertainty**: When `breakout_groups = true` and `training = true`, is `f` required to be on or off?  
   - **Evidence**: R07 and R10 show conflicting outcomes (task success with `f` on/off).  

2. **Device `c`**  
   - **Uncertainty**: Does `c` need to be on for `training = true` or `remote_attendees = true` when `breakout_groups = false`?  
   - **Evidence**: R12 and R18 show `c` being turned off or on under similar conditions.  

3. **Device `y`**  
   - **Uncertainty**: Should `y` be on/off when `remote_attendees = true` and `training = true`?  
   - **Evidence**: R16 and R19 show conflicting outcomes (task success with `y` off/on).  

4. **Device `e`**  
   - **Uncertainty**: Is `e` required for `large_meeting = true` when `breakout_groups = false`?  
   - **Evidence**: R08 and R15 show `e` being on/off under similar conditions.  

---

## Notes
- **Overlapping Attributes**: Rules for combinations of attributes (e.g., `breakout_groups + remote_attendees`) take precedence over single-attribute rules.  
- **Failed Tasks**: If `task_success = false`, re-evaluate device states for untested attributes (e.g., `presentation`, `training`) and ensure no device is left in an ambiguous state.  
- **Default States**: If no rules apply, assume devices remain in their initial state unless explicitly required by a rule.  

**Citations**: Rules derived from trajectories R01–R20, with unresolved cases identified where evidence conflicts or is insufficient.