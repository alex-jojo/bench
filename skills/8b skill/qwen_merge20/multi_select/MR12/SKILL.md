

```markdown
# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Initialize**: Start with the room's initial device states.
2. **Check Attributes**: Evaluate the booking's `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` values.
3. **Apply Rules Sequentially**: For each device, apply the rule that matches the current attribute combination. Set devices one at a time, verifying the updated state after each change.
4. **Final Check**: Call `ready()` when all required devices are on and others are off. If the initial state matches the target, call `ready()` immediately.

---

## Conditional Rules

### Device 'a'
- **Required On** if:
  - `training` is true (R02, R04, R07, R12, R13, R16, R17, R20)
  - `presentation` is true and `remote_attendees` is true (R16, R17)
  - `remote_attendees` is true (R05, R07)
- **Required Off** if:
  - `training` is false (R16)
- **Always On**:
  - In `large_meeting` and `breakout_groups` scenarios (R03, R04, R13)

### Device 'b'
- **Required On** if:
  - `training` is true (R02, R04, R07, R12, R13, R16, R17, R20)
  - `presentation` is true and `remote_attendees` is true (R16, R17)
  - `large_meeting` and `breakout_groups` are both true (R03, R04)
- **Always On**:
  - In `large_meeting` and `breakout_groups` scenarios (R03, R04, R13)

### Device 'c'
- **Required On** if:
  - `training` is true (R02, R04, R07, R12, R13, R16, R17, R20)
  - `large_meeting` is true (R03, R04, R13)
- **Required Off** if:
  - `presentation` is true (R06)

### Device 'd'
- **Required On** if:
  - `remote_attendees` is true (R05, R07, R14, R16, R17)
- **Required Off** if:
  - `training` is true (R16)
  - `large_meeting` and `breakout_groups` are both true (R03, R04)

### Device 'f'
- **Required On** if:
  - `large_meeting` is true (R04, R07, R13)
  - `breakout_groups` is true (R01, R03, R04, R13)
- **Required Off** if:
  - `large_meeting` and `breakout_groups` are both false (R12)
  - `training` is true (R16)

### Device 'x'
- **Required On** if:
  - `presentation` is true (R02, R06, R12, R16, R17)
- **Required Off** if:
  - `training` is true (R06, R16)
  - `large_meeting` and `breakout_groups` are both true (R03, R04)

### Device 'y'
- **Required Off** if:
  - `large_meeting` and `breakout_groups` are both false (R12)
  - `training` is true (R16)
- **Always Off**:
  - In `large_meeting` and `breakout_groups` scenarios (R03, R04, R13)

### Device 'e'
- **Required On** if:
  - `large_meeting` is true (R03, R04, R13)
- **Required Off** if:
  - `training` is true (R16)

---

## Unresolved Cases

1. **Device 'a' and 'b' Dependencies**:
   - Conflicting evidence: Some rules tie 'a' to `training` alone, while others link it to `presentation` and `remote_attendees` together (R16, R17). No resolution for overlapping conditions.

2. **Device 'd' and 'y' in Large Meetings**:
   - Unclear if 'd' and 'y' are required for `large_meeting` or only under specific sub-conditions (e.g., `breakout_groups`).

3. **Device 'c' and 'e' for `training`**:
   - Conflicting evidence: 'c' is required for `training` (R02, R04), but 'e' is not explicitly tied to `training` in any rule (R16).

4. **Device 'f' and 'breakout_groups'**:
   - Some rules suggest 'f' is required for `breakout_groups` (R01, R03), while others link it to `large_meeting` (R04, R07). No clear precedence.

5. **Device 'x' and 'presentation'**:
   - While 'x' is required for `presentation` (R02, R06), its state is not explicitly tied to `remote_attendees` or `training` in any rule.

6. **Device 'd' and 'remote_attendees'**:
   - 'd' is required for `remote_attendees` (R05, R07), but its necessity in other scenarios (e.g., `training` or `breakout_groups`) remains untested.

7. **Default States**:
   - Devices like 'b', 'd', and 'y' may have default on/off states, but their necessity is not universally tied to attributes (R12, R16).

---

## Notes
- **Precedence**: Rules for `training` and `large_meeting` take precedence over `breakout_groups` in overlapping conditions (R03, R04).
- **Exceptions**: Devices not explicitly mentioned in rules (e.g., 'g', 'z') are assumed to be off unless required by an attribute.
- **Task Failure**: A failed submission indicates incomplete setup but does not identify specific mistakes (R06, R15).
```