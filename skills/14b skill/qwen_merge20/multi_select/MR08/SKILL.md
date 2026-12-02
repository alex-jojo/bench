

# Room Setup Skill for MR08

## Application Procedure

1. **Evaluate Booking Attributes**: Check the current booking's attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.

2. **Determine Required Devices**: Apply the conditional rules below to decide which devices should be on or off based on the attributes.

3. **Adjust Device States**: Use `set_device(device, on)` to toggle devices to their required state. Ensure each device is set one at a time, reading the updated `on-list` after each action.

4. **Confirm Readiness**: Call `ready()` when all required devices are on and all others are off. If the initial state already matches the target, call `ready()` immediately.

---

## Conditional Rules

### **1. Breakout Groups (breakout_groups = true)**
- **Device `f` must be on**.
- **If `training` is also true**:
  - **Devices `a`, `b`, `c`, `d`, `e`, `f` must be on**.
  - **Device `y` must be off**.
- **If `large_meeting` is also true**:
  - **Devices `d` and `f` must be on**.
  - **Device `c` must be off** (based on R18).

### **2. Training (training = true)**
- **If `remote_attendees` is also true**:
  - **Devices `a` and `b` must be on**.
  - **Device `f` must be off**.
  - **Devices `d` and `e` remain on if initially on** (R08).
- **If `breakout_groups` is also true**:
  - **Devices `a`, `b`, `c`, `d`, `e`, `f` must be on**.
  - **Device `y` must be off** (R13, R11).

### **3. Presentation (presentation = true)**
- **If `remote_attendees` is also true**:
  - **Devices `a`, `b`, `c`, `d` must be on**.
  - **Devices `f` and `x` must be off** (R16).
- **If `training` is also true**:
  - **Devices `a`, `b`, `c`, `d`, `e` must be on**.
  - **Devices `f` and `y` must be off** (R12).

### **4. Remote Attendees (remote_attendees = true)**
- **If `large_meeting` is also true**:
  - **Devices `a`, `b`, `d`, `e` must be on**.
  - **Device `f` must be off** (R07).
- **If `training` is also true**:
  - **Devices `a`, `b` must be on**.
  - **Device `f` must be off** (R08).

### **5. Large Meeting (large_meeting = true)**
- **If `breakout_groups` is also true**:
  - **Devices `d` and `f` must be on**.
  - **Device `c` must be off** (R18).

### **6. Combined Attributes (presentation, remote_attendees, training, breakout_groups = true; large_meeting = false)**
- **Devices `a`, `b`, `c`, `d`, `e`, `f` must be on**.
- **Devices `x` and `y` must be off** (R20).

---

## Unresolved Cases

- **Conflict in `f` State**: When `presentation` and `training` are true, `f` must be off (R12), but when `presentation`, `remote_attendees`, `training`, and `breakout_groups` are true, `f` must be on (R20). This conflict requires further testing to determine priority.
- **Device `d` State**: In some cases, `d` is required (R04, R18), while in others it is not (R12). Its status depends on overlapping attributes like `large_meeting` and `breakout_groups`.
- **Device `e` State**: No consistent rule for `e` when only `breakout_groups` is true. Its state may depend on other attributes like `training` or `large_meeting`.

---

## Notes

- **Initial State**: If a device is already in the correct state, no action is needed. Only changes to incorrect states earn rewards.
- **Task Success**: Ensure all required devices are on and all others are off before calling `ready()`. A failed task may indicate missing devices or incorrect states for untested attribute combinations.
- **Policy Limitation**: Rules are based on up to two attributes. Complex combinations (e.g., all five attributes true) may require additional testing.