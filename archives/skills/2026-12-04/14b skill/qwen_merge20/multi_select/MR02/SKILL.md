

```markdown
# Room Setup Policy for Booking Attributes

## Application Procedure

1. **Identify Booking Attributes**: Check the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` from the booking observation.
2. **Apply Conditional Rules**: Use the following rules to determine the required state of each device:
   - **Breakout Groups (`breakout_groups`: true)**:
     - **Devices a and b must be on**.
     - **Devices d, x, y must be off** (unless overridden by other attributes).
   - **Remote Attendees (`remote_attendees`: true)**:
     - **Devices d, e, f must be on** (unless `breakout_groups`: false).
     - **Device c must be off** (unless `training`: true).
   - **Training (`training`: true)**:
     - **Device b must be on** (unless `breakout_groups`: false).
     - **Device c must be off** (unless `presentation`: true).
   - **Large Meeting (`large_meeting`: true)**:
     - **Devices d and e must be on** (unless `breakout_groups`: true).
   - **Presentation (`presentation`: true)**:
     - **Device a must be on**.
     - **Devices f and y must be off** (unless `remote_attendees`: true).
3. **Resolve Conflicts**: 
   - If multiple rules apply (e.g., `training` and `breakout_groups`: true), prioritize the most specific combination (e.g., `training` and `breakout_groups` override `training` alone).
   - If a rule conflicts with another (e.g., `remote_attendees`: true requires `d` on, but `breakout_groups`: true requires `d` off), the task may fail unless additional attributes are tested.
4. **Set Devices**: Use `set_device(device, on)` for each device based on the resolved rules. Only one switch may be changed per call.
5. **Confirm Readiness**: Call `ready()` when all required devices are on and others are off. If the initial state matches the target, call `ready()` immediately.

## Conditional Rules

| Attribute Combination                          | Required Devices On | Required Devices Off | Notes |
|-----------------------------------------------|---------------------|----------------------|-------|
| `breakout_groups`: true                       | a, b                | d, x, y              | Confirmed by R01, R19, R14 |
| `remote_attendees`: true, `training`: true    | a, b, d             | c, f, y              | Confirmed by R07, R11 |
| `remote_attendees`: true, `breakout_groups`: true | a, b, d, e, f | c, x, y              | Confirmed by R05, R15 |
| `presentation`: true, `training`: true        | a, b                | f, y                 | Confirmed by R12, R16 |
| `presentation`: true, `remote_attendees`: true, `large_meeting`: true | a, b, c, d, e | f, x                 | Confirmed by R17, R20 |
| `training`: true, `breakout_groups`: true     | a, b, x             | d, f, y              | Confirmed by R19, R04 |
| `large_meeting`: true, `breakout_groups`: true | a, b, e             | d, x, y              | Confirmed by R04, R14 |

## Unresolved Cases

- **Device c**: Its state depends on multiple attributes (e.g., `training`: true requires it off, but `presentation`: true may require it on). No definitive rule exists for all combinations.
- **Device e**: Required in some breakout group scenarios (R05, R06), but excluded in others (R01, R07). Its state may depend on `remote_attendees` or `large_meeting`.
- **Device y**: Excluded in most cases (e.g., `remote_attendees`: true), but included in others (R17). Its role is unclear without further data.
- **Task Failure**: If the final state meets all rules but `task_success` is false (e.g., R15, R17), additional devices or attributes may be required. This remains unresolved.

## Policy Constraints

- Each device's state is determined by **at most two attributes** (e.g., `remote_attendees` and `breakout_groups`).
- **Failed submissions** (e.g., R15, R19) indicate unresolved dependencies, but do not confirm incorrect device states.
- **Initial state** must be respected unless explicitly changed by a rule (e.g., `a` is on if initially on and required).
```