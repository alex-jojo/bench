

```markdown
# Room Setup Skill for MR01

## Application Procedure
1. **Initialize**: Check the current on-list of devices. 
2. **Evaluate Attributes**: Determine the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
3. **Apply Rules**: For each device, apply the following conditional rules based on the attributes. If a device is already in the correct state, leave it. If not, toggle it using `set_device(device, on)`.
4. **Final Check**: Call `ready()` only when all required devices are on and all others are off. Reserve one call for submission.

## Conditional Rules
### Device a
- **On** if:
  - `breakout_groups` is true (R01, R03, R06, R07, R12, R19)
  - `training` is true (R02, R03, R04, R12, R19)
  - `large_meeting` is true (R04, R07, R09)
  - Always on (R12)
- **Off** only if explicitly contradicted (e.g., by `presentation` or `remote_attendees`).

### Device b
- **On** if:
  - `remote_attendees` is true (R02, R03, R06, R07, R12)
  - `training` is true (R02, R03, R04, R12)
  - Always on (R12)
  - `presentation` is true (R12)
- **Off** only if explicitly contradicted.

### Device c
- **On** if:
  - `training` is true (R02, R03, R04, R12, R19)
  - `large_meeting` is true (R09, R19)
  - Always on (R12)
- **Off** only if explicitly contradicted.

### Device d
- **On** if:
  - `breakout_groups` is true (R03, R07, R13)
  - `training` is true (R03, R13)
  - `large_meeting` is true (R09)
- **Off** if:
  - `breakout_groups` is true (R01, R05, R10)
  - `training` is true (R02, R05, R10)
  - `large_meeting` is false (R04)
- **Unresolved**: Conflicts between `breakout_groups` and `training` (R03 vs R05).

### Device e
- **On** if:
  - `training` is true (R02, R03, R04, R06, R12, R19)
  - `large_meeting` is true (R04, R07, R09)
  - `presentation` is true (R12, R16)
- **Off** if:
  - `breakout_groups` is true (R01, R05, R10)
- **Unresolved**: Conflicts between `breakout_groups` and `training` (R03 vs R05).

### Device f
- **On** if:
  - `large_meeting` is false (R09)
  - `training` is false (R09)
- **Off** if:
  - `training` is true (R02, R05, R10, R12)
- **Unresolved**: Ambiguity in `large_meeting` vs `training` interactions.

### Device x
- **On** if:
  - `breakout_groups` is true (R03, R07, R13)
  - `training` is true (R03, R13)
- **Off** if:
  - `breakout_groups` is true (R01, R02, R05, R10)
  - `training` is true (R02, R05, R10)
- **Unresolved**: Conflicts between `breakout_groups` and `training` (R03 vs R05).

### Device y
- **On** if:
  - `large_meeting` is false (R09)
  - `training` is false (R09)
- **Off** if:
  - `training` is true (R02, R05, R10, R12)
- **Unresolved**: Ambiguity in `large_meeting` vs `training` interactions.

## Unresolved Cases
1. **Device d/x Conflicts**: When `breakout_groups` and `training` are both true, conflicting rules for devices d and x (R03 vs R05). No evidence resolves this.
2. **Device e Ambiguity**: Whether `breakout_groups` or `training` overrides device e's state.
3. **Device y Role**: Uncertainty about y's state when `large_meeting` and `training` interact.
4. **Always-On Devices**: Ambiguity about whether devices a and c are always on (R12) or context-dependent.
5. **Presentation Impact**: No evidence confirms how `presentation` affects device states beyond R12.

## Notes
- **Precedence**: Rules are applied in the order of attributes listed. Conflicts are resolved by the most recent evidence.
- **Initial State**: Devices retain their initial state unless explicitly contradicted by an attribute.
- **Task Success**: Final state must match the target derived from the attributes. If all devices start correct, `ready()` can be called immediately.
```