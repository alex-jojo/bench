

```markdown
# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Identify Booking Attributes**: Check the current booking's values for `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Apply Conditional Rules**: Set devices based on the attributes using the following rules:
   - **Training (true)**: Set `a`, `b`, `c`, `d`, `e`, `f` to **on**.
   - **Presentation (true)**: Set `a`, `c`, `e` to **on**.
   - **Remote_attendees (true)**: Set `b`, `y` to **on**.
   - **Large_meeting (true)**: Set `d`, `e`, `f` to **on**.
   - **Breakout_groups (true)**: Set `a`, `b`, `c`, `d`, `e`, `f` to **on**.
   - **Large_meeting (false)**: Set `d`, `x` to **off**.
3. **Final Check**: Confirm all required devices are **on** and others are **off**. Call `ready()` if the final state matches the target.

## Conditional Rules
- **Device `a`**:
  - **On** if `training`, `presentation`, `remote_attendees`, `breakout_groups`, or `large_meeting` is true.
  - **Off** if none of the above are true.
- **Device `b`**:
  - **On** if `training`, `remote_attendees`, `breakout_groups`, or `large_meeting` is true.
  - **Off** if none of the above are true.
- **Device `c`**:
  - **On** if `training`, `presentation`, `breakout_groups`, or `large_meeting` is true.
  - **Off** if none of the above are true.
- **Device `d`**:
  - **On** if `training` or `large_meeting` is true.
  - **Off** if both are false.
- **Device `e`**:
  - **On** if `large_meeting`, `breakout_groups`, or `presentation` is true.
  - **Off** if `large_meeting` is false.
- **Device `f`**:
  - **On** if `large_meeting` or `breakout_groups` is true.
  - **Off** if both are false.
- **Device `x`**:
  - **Off** if `large_meeting` is false.
  - **Off** if `training` or `breakout_groups` is true.
- **Device `y`**:
  - **On** if `remote_attendees` is true and `large_meeting` is false.
  - **Off** if `large_meeting` is true or `remote_attendees` is false.

## Unresolved Cases
1. **Device `c`**:
   - Conflicting evidence exists when `large_meeting` is false. Some sources suggest it should be on (e.g., R11, R12), while others imply it should be off (e.g., R09). The policy does not explicitly resolve this.
2. **Device `e`**:
   - In some cases, `e` is off when `large_meeting` is false (e.g., R01, R03), but other sources suggest it should be on (e.g., R09, R13). The trajectory indicates it should be on when `presentation` or `breakout_groups` are true.
3. **Device `y`**:
   - While `y` is on when `remote_attendees` is true and `large_meeting` is false (R07, R16), its necessity for `remote_attendees` is not explicitly confirmed by the policy.
4. **Device `x`**:
   - Some sources suggest `x` should be off when `large_meeting` is false (R01, R03), but others imply it may be required in other contexts (R15, R19). The policy does not definitively resolve this.

## Policy Compliance
- Each device is determined by at most two attributes (e.g., `a` is on for `training` and `breakout_groups`).
- Devices not tied to any attribute (e.g., `c`, `x`, `y`) are set based on the most relevant attributes or explicitly excluded.
- The final state must match the target for all required devices, with no device left in an incorrect state.

## Task Success Criteria
- **Success**: All required devices are on, and others are off. Call `ready()` only once.
- **Failure**: If the final state does not match the target, adjust devices based on the most supported rules and retry.
```