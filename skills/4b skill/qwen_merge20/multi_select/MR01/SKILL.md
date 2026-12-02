

```markdown
# Room Setup Policy for Booking Attributes

## Application Procedure
1. **Check Booking Attributes**: Verify the values of `training`, `breakout_groups`, `large_meeting`, `remote_attendees`, and `presentation`.
2. **Apply Rules to Devices**: Set devices based on the following conditions:
   - **Always On**: Devices `a` and `b` are required when `breakout_groups: true`.
   - **Training → a on**: If `training: true`, device `a` must be on.
   - **Presentation → a on**: If `presentation: true`, device `a` must be on.
   - **Remote_attendees → e on**: If `remote_attendees: true`, device `e` must be on.
   - **Large_meeting → a, b, d on**: If `large_meeting: true`, devices `a`, `b`, and `d` must be on.
   - **Breakout_groups → d, x off**: If `breakout_groups: true`, devices `d` and `x` must be off.
   - **Breakout_groups → f off**: If `breakout_groups: true`, device `f` must be off.
   - **Breakout_groups → y off**: If `breakout_groups: true`, device `y` must be off.
3. **Set Devices Individually**: Toggle devices one at a time, checking the updated on-list after each change.
4. **Confirm Readiness**: Call `ready()` when all required devices are on and all others are off. If the initial state matches the target, call `ready()` immediately.

## Conditional Rules
- **Device a**:
  - **On** if `training: true`, `presentation: true`, or `large_meeting: true`.
  - **Off** if no attributes above are true.
- **Device b**:
  - **On** if `breakout_groups: true` or `large_meeting: true`.
  - **Off** otherwise.
- **Device d**:
  - **On** if `large_meeting: true` and `breakout_groups: false`.
  - **Off** if `breakout_groups: true` (conflicting evidence exists; unresolved).
- **Device e**:
  - **On** if `remote_attendees: true`.
  - **Off** otherwise.
- **Device f**:
  - **Off** if `breakout_groups: true`.
  - **On** if `breakout_groups: false` (untested; unresolved).
- **Device x**:
  - **Off** if `breakout_groups: true`.
  - **On** if `breakout_groups: false` (untested; unresolved).
- **Device y**:
  - **Off** if `breakout_groups: true`.
  - **On** if `breakout_groups: false` (untested; unresolved).

## Unresolved Cases
1. **Device d**: Conflicting evidence exists. When `breakout_groups: true`, some sources require it to be on (R03), while others require it to be off (R07). No definitive rule resolves this.
2. **Device f/x/y**: These devices are off when `breakout_groups: true` (R03, R07), but their status when `breakout_groups: false` is untested. No attributes explicitly govern their state in all cases.
3. **Device c**: Required in some scenarios (R03, R04) but not explicitly tied to any attribute. Its state is ambiguous.
4. **Device g/h**: Not referenced in any trajectory, so their required states are untested.
5. **Device d in large_meeting**: When `large_meeting: true` and `breakout_groups: true`, some sources require `d` to be on (R03), while others require it to be off (R07). No clear policy resolves this.

## Policy Notes
- **Maximum Two Attributes**: Devices are required by at most two attributes. For example, `a` is tied to `training`, `presentation`, and `large_meeting`.
- **Fixed Devices**: Devices like `b`, `d`, `f` may have fixed states unrelated to attributes (e.g., ambient lighting, pre-scheduled equipment).
- **Task Success**: A failed submission (e.g., turning `d` off when it should be on) is evidence against the target state for that episode, but not a general rule.

## Final Check
Call `ready()` only when all required devices are on and all others are off. If the initial state matches the target, call `ready()` immediately.
```