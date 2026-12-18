

# Device Enablement Skill for Meeting Booking

## Application Procedure
1. **Initialize**: Start with all devices off.
2. **Enable Devices**: Use `enable_device(device)` for each required device based on the rules below.
3. **Confirm Setup**: Call `ready()` once all required devices are enabled. Success requires an exact match of required devices.

## Conditional Rules

### **Main Lighting (a)**
- **Required** if `large_meeting = true` or `training = true`.

### **Door Occupancy Sign (b)**
- **Required** if `large_meeting = true` or `training = true` or `remote_attendees = true`.

### **Projector (c)**
- **Required** if `presentation = true` or `training = true` and `breakout_groups = true`.

### **Video Conferencing Terminal (d)**
- **Required** if `remote_attendees = true` or `training = true` and `large_meeting = true`.

### **Lectern Amplification (e)**
- **Required** if `training = true` or `presentation = true` or `large_meeting = true` or `breakout_groups = true`.

### **Shared Whiteboard Link (f)**
- **Required** if `breakout_groups = true` or `training = true`.

### **Background Music (x)**
- **Not required** in any tested scenario. Exclude unless explicitly stated.

### **Decorative Lights (y)**
- **Not required** in any tested scenario. Exclude unless explicitly stated.

## Unresolved Cases
1. **Device `e` (Lectern Amplification)**: Required for `training`, `presentation`, `large_meeting`, and `breakout_groups`, but some scenarios (e.g., R06) suggest it may not be required for training with breakout groups. Further testing is needed.
2. **Device `c` (Projector)**: Required for `presentation` and `training` with `breakout_groups`, but R06 shows it may not be required for training without presentation. Ambiguity exists.
3. **Device `d` (Video Conferencing Terminal)**: Required for `remote_attendees` and `training` with `large_meeting`, but R06 shows it may not be required for training without remote attendees. Ambiguity exists.
4. **Device `x` and `y`**: Not tested in critical scenarios. Exclude unless untested conditions apply.

## Notes
- **Priority**: Always enable devices based on the most specific attribute match (e.g., `training = true` overrides general rules).
- **Exclusions**: Avoid enabling `x` or `y` unless explicitly required by untested policies.
- **Policy Compliance**: Devices are required based on attributes, not names. Ensure alignment with the fixed setup policy.