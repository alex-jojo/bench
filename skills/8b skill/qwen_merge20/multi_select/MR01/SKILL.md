

# Device Requirements for Meeting Setup

## Application Procedure

1. **Enable Main Lighting (a)** as it is always required.
2. **Check for remote_attendees**:
   - If true, enable **Video Conferencing Terminal (d)**.
3. **Check for presentation**:
   - If true, enable **Projector (c)** and **Lectern Amplification (e)**.
4. **Check for training**:
   - If true, enable **Lectern Amplification (e)** and **Shared Whiteboard Link (f)**.
5. **Check for breakout_groups**:
   - If true, enable **Shared Whiteboard Link (f)**.
6. **Check for large_meeting**:
   - If true, enable **Door Occupancy Sign (b)**.

## Conditional Rules

- **Main Lighting (a)** is always required.
- **Video Conferencing Terminal (d)** is required if `remote_attendees` is true.
- **Projector (c)** is required if `presentation` is true.
- **Lectern Amplification (e)** is required if `training` or `presentation` is true.
- **Shared Whiteboard Link (f)** is required if `training` or `breakout_groups` is true.
- **Door Occupancy Sign (b)** is required if `training` or `large_meeting` is true.

## Unresolved Cases

- **Decorative Lights (y)** and **Background Music (x)** are not required in any scenario unless specified by additional attributes not covered in this skill.
- **Door Occupancy Sign (b)** may be optional in small groups (large_meeting = false) when training is true, but the evidence suggests it is required in such cases.
- **Shared Whiteboard Link (f)** may not be required in all breakout group scenarios, but the evidence indicates it is necessary when breakout_groups is true.

## Exclusions

- Devices like **c (Projector)** are not required when `presentation` is false.
- **d (Video Conferencing Terminal)** is not required when `remote_attendees` is false.
- **e (Lectern Amplification)** is not required when both `training` and `presentation` are false.
- **f (Shared Whiteboard Link)** is not required when neither `training` nor `breakout_groups` is true.
- **b (Door Occupancy Sign)** is not required when neither `training` nor `large_meeting` is true.

This skill is based on the observed cases and applies to the specific attributes mentioned. It does not cover all possible scenarios, and some exceptions may exist based on venue policies not explicitly tied to the attributes.