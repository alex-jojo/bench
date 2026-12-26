

```markdown
# Synthesized Skill for Device Configuration in Room Booking

## Application Procedure

1. **Initialize**: Start with all devices off. Use `enable_device(device)` to activate devices one at a time. Each device must be enabled exactly once if required.
2. **Evaluate Conditions**: For each device, check the five attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`) to determine if it is required.
3. **Enable Required Devices**: Based on the conditional rules below, enable all and only the required devices.
4. **Confirm Readiness**: Call `ready()` when the on-list contains exactly the required devices. No extra or missing devices are allowed.

---

## Conditional Rules

| Device | Required When | Notes |
|--------|----------------|-------|
| **a (Main lighting)** | Always required | Confirmed by reward in all successful episodes. No evidence supports conditional exclusion. |
| **b (Door occupancy sign)** | `large_meeting = true` | Required for large groups. Not required if `large_meeting = false`. |
| **c (Projector)** | `presentation = true` | Required for presentations. Not required otherwise. |
| **d (Video conferencing terminal)** | `remote_attendees = true` | Required for remote participants. Not required otherwise. |
| **e (Lectern amplification)** | `training = true` and `presentation = true` | Required for training sessions with presentations. Uncertain if required for training alone. |
| **f (Shared whiteboard link)** | `breakout_groups = true` | Required for breakout groups. Not required otherwise. |
| **x (Background music)** | Never required | Excluded in all episodes with no reward or success. |
| **y (Decorative lights)** | Never required | Excluded in all episodes with no reward or success. |

---

## Supported Cases

- **Training with Presentation and Remote Attendees**  
  Required: `a`, `b`, `d`, `c`, `e`  
  Excluded: `f`, `x`, `y`  

- **Large Meeting with Breakout Groups**  
  Required: `a`, `b`, `f`  
  Excluded: `c`, `d`, `e`, `x`, `y`  

- **Breakout Groups without Large Meeting**  
  Required: `f`  
  Excluded: `a`, `b`, `c`, `d`, `e`, `x`, `y`  

- **Remote Attendees without Presentation**  
  Required: `d`, `a`  
  Excluded: `b`, `c`, `e`, `f`, `x`, `y`  

---

## Unresolved Cases

1. **Main Lighting (a)**:  
   - Always required? Or only in large meetings or training sessions?  
   - Evidence: Enabled in all successful episodes, but no explicit exclusion rule exists.

2. **Lectern Amplification (e)**:  
   - Required only when `training = true` and `presentation = true`?  
   - Uncertain if required for training alone or other scenarios.

3. **Door Occupancy Sign (b)**:  
   - Required only for `large_meeting = true`?  
   - No evidence confirms or denies its necessity when `large_meeting = false` but `training = true`.

4. **Shared Whiteboard Link (f)**:  
   - Required only for `breakout_groups = true`?  
   - No evidence confirms or denies its necessity for `breakout_groups = true` and `training = true`.

---

## Exclusions

- **x (Background music)** and **y (Decorative lights)**:  
  - Never required in any observed scenario. No reward or success was recorded when enabled.

- **c (Projector)**:  
  - Not required when `presentation = false` (e.g., training, breakout groups, or large meetings without presentations).

- **e (Lectern amplification)**:  
  - Not required when `training = false` or `presentation = false`.

---

## Policy Compliance

- **Device Names vs. Requirements**:  
  - Do not assume a device is required based on its name (e.g., "shared whiteboard" for breakout groups). Use only the attributes and observed rewards to determine requirements.

- **Exact Match Requirement**:  
  - The final on-list must match the required devices exactly. Extra or missing devices cause failure, even if some are correct.

- **Single Example Limitation**:  
  - Rules derived from a single episode may not generalize. Further testing is needed for edge cases (e.g., `large_meeting = true` and `breakout_groups = true`).

---

## Final Notes

- Use the **device catalog** to map IDs to names for clarity.  
- Prioritize enabling devices based on attributes and supported rules.  
- Avoid enabling devices that are explicitly excluded (e.g., `x`, `y`).  
- If uncertain about a device's requirement, skip it to avoid failure.
```