

```markdown
# Room Setup Policy for Booking Attributes

## Application Procedure
1. **Check the current booking attributes**: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`.
2. **Apply the following rules** to determine device states:
   - For each device, follow the rules based on the attributes.
   - Set devices one at a time, reading the updated on-list after each action.
3. **Call `ready()`** when all required devices are on and all others are off. Reserve one call to finish.

---

## Conditional Rules

### 1. **Breakout Groups (true)**
- **Devices a, b, c, d, e, f must be on**.
- **Device y must be off**.

### 2. **Training (true)**
- **Devices a, b, d, e, f must be on**.
- **Device y must be off**.

### 3. **Presentation (true)**
- **Devices b, d, e, f must be on**.
- **Device y must be off**.

### 4. **Remote Attendees (true)**
- **Device x must be on**.
- **Device y must be off**.

### 5. **Large Meeting (true)**
- **Devices a, c, e must be on**.
- **Devices d, x must be off**.

---

## Unresolved Cases

- **Device d**: Conflicting requirements when both `large_meeting` and `breakout_groups` are true. Sources indicate `d` is on for `breakout_groups` (R05) but off for `large_meeting` (R09). The skill assumes `breakout_groups` takes precedence in this case.
- **Device y**: Required to be off in most scenarios, but in R07, turning it off caused task failure, suggesting it should be on. This remains unresolved.
- **Device c**: Required to be on for `large_meeting` (R09) and `breakout_groups` (R05), but its status is untested in other scenarios.
- **Device x**: Required to be on for `remote_attendees` (R10), but off for `large_meeting` (R09). This is resolved by the `remote_attendees` rule.
- **Device a**: Required in multiple scenarios (training, breakout, large, presentation, remote). The policy allows up to two attributes, so it is considered required by overlapping conditions.

---

## Notes
- **Device y** is explicitly off in most cases, but its status is ambiguous in some scenarios (R07, R19).
- **Device x** is on only when `remote_attendees` is true; otherwise, it is off.
- **Device c** is on for `large_meeting` and `breakout_groups`, but its status in other scenarios is untested.
- **Device d** is on for `breakout_groups` and `training`, but off for `large_meeting` when both are true. The skill prioritizes `breakout_groups` in such cases.

---

## Policy Implications
- Each device is required by at most two attributes, as per the policy.
- Conflicts between attributes are resolved based on the most specific or recent evidence in the sources.
- Unresolved cases are noted, and the skill does not make assumptions beyond the provided data.
```