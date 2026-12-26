

```markdown
# Device Configuration Skill for Meeting Booking

## Application Procedure
1. **Enable devices** one at a time using `enable_device(device)`.
2. **Confirm readiness** by calling `ready()` once all required devices are enabled.
3. **Verify** the final on-list matches the required devices exactly.

## Conditional Rules
### Required Devices
- **Main lighting (a)**: Always required for **large_meeting = true**.
- **Door occupancy sign (b)**: Required for **large_meeting = true**.
- **Projector (c)**: Mandatory for **presentation = true**.
- **Video conferencing terminal (d)**: Required for **remote_attendees = true**.
- **Shared whiteboard link (f)**: Required for **breakout_groups = true**.
- **Lectern amplification (e)**: Required for **training = true**.

### Excluded Devices
- **Background music (x)**: Never required for training sessions or large meetings (confirmed by zero reward in multiple trajectories).
- **Decorative lights (y)**: Not tested in this context; no evidence supports necessity.

### Special Cases
- **Training with remote attendees and presentations**:
  - **Lectern amplification (e)** is required for training sessions, regardless of presentation status.
  - **Video conferencing terminal (d)** is required for remote attendees.
- **Large meetings with breakout groups**:
  - **Shared whiteboard link (f)** is required for breakout groups.
  - **Main lighting (a)** and **door occupancy sign (b)** are required for large meetings.

## Unresolved Cases
1. **Door occupancy sign (b)**: While tied to large_meeting, its necessity for remote_attendees remains untested.
2. **Lectern amplification (e)**: Required for training sessions, but its necessity for presentations (without training) is unresolved.
3. **Decorative lights (y)**: May be optional for ambiance, but no evidence supports inclusion.
4. **Shared whiteboard link (f)**: Required for breakout_groups, but its use in non-breakout scenarios is unconfirmed.

## Evidence-Based Exclusions
- **Background music (x)**: Enabled in some trajectories but earned zero reward, confirming it is unnecessary for this setup.
- **Projector (c)**: Not required when **presentation = false** (e.g., training sessions without presentations).
- **Video conferencing terminal (d)**: Not required when **remote_attendees = false** (e.g., in-person meetings).

## Policy Compliance
- **No assumptions** based on device names. Use only evidence from trajectories.
- **Attributes drive requirements**: Each device is evaluated based on up to two attributes (e.g., `a` for large_meeting, `e` for training).
- **Failures indicate errors**: Missing or extra devices in the final on-list cause task failure.

## Final Notes
- This skill applies to the specific combination of attributes in the observed instance (MR11).
- Conflicts between rules are resolved by attribute precedence and trajectory evidence.
- Unresolved cases require further testing or policy clarification.
```