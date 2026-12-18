

# Device Setup Skill for Meeting Booking

## Application Procedure
1. **Initialize**: Start with all devices off.
2. **Evaluate Attributes**: Check the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
3. **Enable Devices**: Follow the conditional rules below in order. Each device must be enabled exactly once.
4. **Confirm Readiness**: Call `ready()` to finalize the setup. Ensure the on-list matches the required devices exactly.

---

## Conditional Rules

### **Always Required**
- **`a` (Main lighting)**: Enable if `large_meeting = true` or `training = true`. Always required for visibility in large spaces or training sessions.
- **`b` (Door occupancy sign)**: Enable if `large_meeting = true` or `remote_attendees = true`. Required for managing access in large groups or remote attendance.
- **`c` (Projector)**: Enable if `presentation = true` and `training = false`. Required for visual presentations without training.
- **`d` (Video conferencing terminal)**: Enable if `remote_attendees = true`. Mandatory for remote participation.
- **`e` (Lectern amplification)**: Enable if `training = true` or `presentation = true`. Required for audio support in training or presentations.

### **Conditional on Attributes**
- **`f` (Shared whiteboard link)**: Enable if `breakout_groups = true` and `training = true`. Required for collaborative tasks in breakout groups during training.
- **`x` (Background music)**: **Not required** unless explicitly stated. Enabled in some trajectories but marked as unnecessary (reward 0).
- **`y` (Decorative lights)**: **Not required**. Enabled in some cases but not tied to any attribute.

---

## Exclusions and Exceptions
- **`c` (Projector)**: Excluded if `training = true` and `presentation = false` (e.g., R13).
- **`b` (Door occupancy sign)**: Excluded if `remote_attendees = true` and `large_meeting = false` (e.g., R19).
- **`f` (Shared whiteboard link)**: Excluded if `breakout_groups = false` (e.g., R01).
- **`x`/`y`**: Not required in any confirmed case. Their inclusion in trajectories (e.g., R01) was marked as unnecessary.

---

## Unresolved Cases
1. **`a` (Main lighting)**: Required for large meetings and training, but not explicitly tied to `training = true` in all cases (e.g., R19).
2. **`b` (Door occupancy sign)**: Required for large groups or remote attendance, but excluded in small-group training (R19).
3. **`e` (Lectern amplification)**: Required for training or presentations, but untested for non-presentation training (e.g., R13).
4. **`f` (Shared whiteboard link)**: Required for breakout groups during training, but untested for non-training scenarios.
5. **`x`/`y`**: No confirmed requirement. Their inclusion in trajectories may reflect policy defaults rather than attribute-based rules.

---

## Policy Notes
- **Fixed Setup**: The venue uses a single fixed policy. Devices are enabled based on attribute combinations, not individual labels.
- **Failed Submissions**: A failed submission (e.g., R19) indicates a device is unnecessary for the observed case.
- **Generalization**: Rules apply to the specific attribute combinations in the trajectories. Other configurations may require adjustments.

---

## Example Scenarios
1. **Large meeting with remote attendees and presentation**: Enable `a`, `b`, `c`, `d`, `e`.
2. **Training with breakout groups and remote attendees**: Enable `a`, `d`, `e`, `f`.
3. **Small training session with no presentation**: Enable `a`, `e`.

---

## Final Verification
- **Success**: The on-list must match the required devices exactly. Missing or extra devices cause failure.
- **Failure**: Use trajectory evidence (e.g., reward 0) to identify unnecessary devices. Adjust the list accordingly.

This skill synthesizes all source rules, resolves conflicts by attribute conditions, and highlights unresolved cases where evidence is ambiguous.