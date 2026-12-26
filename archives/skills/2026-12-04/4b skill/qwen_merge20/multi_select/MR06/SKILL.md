

```markdown
# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Identify Booking Attributes**: Check the current booking's attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`).
2. **Apply Device Rules**: Set devices based on the following conditional rules. Each device is required by at most two attributes.
3. **Final Check**: Call `ready()` only after all required devices are on and all others are off.

## Conditional Rules

### 1. `breakout_groups` is true
- **Required Devices**: `a`, `b`, `f` must be **on**.
- **Excluded Devices**: `d`, `x` must be **off**.
- **Policy**: Breakout groups require smaller-group equipment (a, b, f) and exclude devices for large meetings (d, x).

### 2. `training` is true
- **Required Devices**: `a`, `b`, `e`, `f` must be **on**.
- **Excluded Devices**: `d`, `x`, `y` must be **off**.
- **Policy**: Training sessions require audio/video (a, b, e, f) and exclude remote or presentation-specific devices (d, x, y).

### 3. `presentation` is true
- **Required Devices**: `a`, `e`, `f`, `y` must be **on**.
- **Excluded Devices**: `d`, `x` must be **off**.
- **Policy**: Presentation requires projectors (a, e, f) and screens (y), excluding remote (d, x) and large-meeting devices.

### 4. `remote_attendees` is true
- **Required Devices**: `d`, `x` must be **on**.
- **Excluded Devices**: `c`, `y` must be **off**.
- **Policy**: Remote attendance requires remote access (d, x) and excludes non-essential devices (c, y).

### 5. `large_meeting` is true
- **Required Devices**: `e`, `f` must be **on**.
- **Excluded Devices**: `d`, `x` must be **off**.
- **Policy**: Large meetings require large-group equipment (e, f) and exclude remote (d, x) and breakout devices.

### 6. Always Required Devices
- **Always On**: `a`, `b` (required regardless of attributes).
- **Always Off**: `c` (never required by any attribute).

### 7. Conflicting Attributes
- **`training` and `breakout_groups`**: Devices `a`, `b`, `f` are on (both require these).
- **`training` and `presentation`**: Devices `a`, `e`, `f` are on (both require these).
- **`presentation` and `remote_attendees`**: Devices `a`, `d`, `x` are on (both require these).

## Unresolved Cases
- **Device `c`**: Not required by any attribute, but its state depends on the initial on-list and policy exceptions (e.g., in R05, `c` is off; in R08, `c` is on).
- **Device `y`**: Required by `presentation` (true) but turned off in some cases (e.g., R02, R01). Conflicts with `training` and `breakout_groups`.
- **Device `d`**: Required by `remote_attendees` (true) and `large_meeting` (true) but turned off in some cases (e.g., R01, R04). Conflicts with `breakout_groups`.
- **Device `x`**: Required by `remote_attendees` (true) and `presentation` (true) but turned off in some cases (e.g., R01, R02). Conflicts with `breakout_groups`.

## Policy Notes
- Devices are required based on **at most two attributes**. If multiple attributes apply, the device is on if required by any of them; otherwise, it is off.
- Failed submissions are evidence against the observed case only. Positive rules are based on supporting evidence from the sources.
- The final on-list must match the target state for all required devices and exclude others.

## Example Workflow
1. **Check Attributes**: If `breakout_groups` is true, set `a`, `b`, `f` to on and `d`, `x` to off.
2. **Check for Conflicts**: If `training` is true, ensure `a`, `b`, `e`, `f` are on and `d`, `x`, `y` are off.
3. **Final Check**: Call `ready()` only after all required devices are on and all others are off.

This skill synthesizes the sources into a coherent policy, resolving conflicts where possible and noting unresolved cases based on the provided evidence.
```