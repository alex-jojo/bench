

# Device Enablement Skill for Meeting Booking

## Application Procedure
1. Initialize with all devices off.
2. Evaluate each attribute and enable devices based on conditional rules.
3. Confirm readiness by calling `ready()` once all required devices are enabled.
4. Verify the final on-list contains exactly the required devices.

## Conditional Rules
### Always Required
- **Main lighting (a)**: Required for all meetings (always on).
- **Door occupancy sign (b)**: Required for large meetings (`large_meeting = true`) and when room is in use.

### Attribute-Driven Requirements
- **Projector (c)**: Required if `presentation = true` or `breakout_groups = true` (evidence from R02, R16).
- **Video conferencing terminal (d)**: Required if `remote_attendees = true` (R05, R16).
- **Lectern amplification (e)**: Required for training sessions (`training = true`) (R03, R12).
- **Shared whiteboard link (f)**: Required if `breakout_groups = true` (R13, R17).
- **Background music (x)**: Optional; not required for standard setups (R01, R12).
- **Decorative lights (y)**: Optional; not required unless explicitly requested (R01, R12).

### Exclusions
- **Projector (c)**: Not required if `presentation = false` and `breakout_groups = false` (R18).
- **Video conferencing terminal (d)**: Not required if `remote_attendees = false` (R01, R04).
- **Lectern amplification (e)**: Not required if `training = false` (R04).
- **Shared whiteboard link (f)**: Not required if `breakout_groups = false` (R04).
- **Door occupancy sign (b)**: Not required if `large_meeting = false` and `remote_attendees = false` (R10).

## Unresolved Cases
1. **Projector (c)**: May be required for breakout groups, but no explicit policy guidance confirms this (R01, R16).
2. **Shared whiteboard link (f)**: May be necessary for collaboration in breakout groups, but not definitively confirmed (R01, R13).
3. **Door occupancy sign (b)**: Enabled in large meetings but not explicitly tied to any attribute (R02, R16).
4. **Background music (x)**: Could be optional in some scenarios, but its necessity is untested (R01, R12).
5. **Decorative lights (y)**: Not addressed in any trajectory, leaving ambiguity (R01, R12).

## Precedence and Exceptions
- **Training sessions** override general rules (e.g., `e` is required for training regardless of other attributes).
- **Remote attendees** require `d` even if `presentation = false` (R12).
- **Breakout groups** require `f` even if `presentation = false` (R13).
- **Large meetings** require `b` and `a` regardless of other attributes (R01, R02).

## Output Requirements
- Final on-list must contain exactly the required devices.
- Missing or extra devices cause failure.
- `ready()` must be called once all devices are enabled.

## Notes
- This skill applies to the specific combination of attributes observed in the instance (large_meeting = true, breakout_groups = true, remote_attendees = false, training = false, presentation = false).
- Device dependencies are based on up to two attributes (e.g., `c` for `presentation` or `breakout_groups`).
- Conflicts between rules are resolved by attribute precedence (e.g., `training` overrides general rules).