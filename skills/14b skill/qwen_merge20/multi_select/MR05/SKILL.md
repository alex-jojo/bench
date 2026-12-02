

```markdown
# Room Setup Policy Skill for MR05

## Application Procedure
1. **Identify Booking Attributes**: Determine the current booking's values for `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Apply Conditional Rules**: Use the rules below to determine the target state for each device.
3. **Execute Device Changes**: Use `set_device(device, on)` to adjust devices to the target state. Only one device can be changed per call.
4. **Call `ready()`**: When all required devices are on and others are off, call `ready()` to finalize the setup.

---

## Conditional Rules

### 1. **Breakout Groups (`breakout_groups: true`)**
- **Devices On**: 
  - `a`, `b`, `d`, `f` (R01, R05, R13)
  - `e` if `training: true` (R02, R04)
- **Devices Off**: 
  - `c` (R05, R13)
  - `x`, `y` (R20)
- **Exceptions**:
  - If `training: true`, `e` must be on (R02, R04).
  - If `remote_attendees: true`, `x` must be on (R15), but this may conflict with `breakout_groups` (R20).

### 2. **Training (`training: true`)**
- **Devices On**:
  - `a`, `b`, `c`, `e` if `presentation: true` (R12)
  - `e` if `breakout_groups: true` (R02, R04)
- **Devices Off**:
  - `f`, `y` if `remote_attendees: false` (R04)
  - `c` if `breakout_groups: true` (R05)

### 3. **Presentation (`presentation: true`)**
- **Devices On**:
  - `a` (R09, R12, R16)
  - `c` if `large_meeting: true` (R09)
  - `d` if `remote_attendees: true` (R17)
- **Devices Off**:
  - `x`, `y` if `breakout_groups: true` (R20)

### 4. **Remote Attendees (`remote_attendees: true`)**
- **Devices On**:
  - `x` (R15)
  - `d` if `presentation: true` (R17)
- **Devices Off**:
  - `f`, `y` if `training: true` (R04)
  - `x`, `y` if `breakout_groups: true` (R20)

### 5. **Large Meeting (`large_meeting: true`)**
- **Devices On**:
  - `c` (R09)
- **Devices Off**:
  - `d`, `x` if `remote_attendees: false` (R09)

---

## Unresolved Cases
- **Conflicts**:
  - `x` must be on when `remote_attendees: true` (R15) but off when `breakout_groups: true` (R20). No explicit priority rule exists.
  - `c` is off when `breakout_groups: true` (R05) but on when `large_meeting: true` (R09). No resolution for overlapping attributes.
- **Untested Combinations**:
  - `training: true` with `large_meeting: true` (no explicit rules).
  - `presentation: true` with `breakout_groups: true` (conflicting rules from R01/R05 vs. R13).
- **Ambiguities**:
  - `b` and `d` are often on in successful setups but lack explicit conditions (R13, R16).
  - `e`'s role is unclear in non-training scenarios (R10, R14).

---

## Notes
- **Single Episode Limitations**: Rules derived from individual episodes (e.g., R01, R05) may not generalize across all attribute combinations.
- **Validation Required**: Conflicting rules (e.g., `x`'s state) require further data to establish precedence.
- **Default Behavior**: If no rules apply, default to turning off all devices unless explicitly required by a single attribute (e.g., `a` for `presentation: true`).
```