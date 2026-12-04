# Meeting Room Configuration for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices in a meeting room according to the fixed setup policy when the booking attributes indicate a large meeting (large_meeting: true).

## Possible Strategies
1. Evaluate the booking attributes (only large_meeting: true is active).
2. Apply attribute-specific rules derived from historical data (e.g., devices required for large meetings).
3. Adjust devices incrementally using set_device() based on inferred rules.
4. Confirm readiness with ready() when all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Device states are determined by evaluating booking attributes against a fixed policy. Rules may involve up to two attributes at a time.
- **multi-select-mr03-r09**: When large_meeting is true (with presentation: true), devices a, b, c, e are required. This suggests that c might be required for large_meeting alone, while others may not be.
- **multi-select-mr03-r11**: Remote attendees and training may require specific devices (a, b, c, d), but these attributes are false in the current context.

## Execution Checklist
1. **Check current on-list**: Devices c, e, f, y are on. Others are off.
2. **Apply rules for large_meeting: true**:
   - If historical data indicates that only device c is required for large_meeting (with other attributes false), turn off e, f, y.
   - If no explicit rule exists, default to turning off non-essential devices (e, f, y) based on patterns from similar scenarios.
3. **Adjust devices**:
   - Call set_device("e", false) if e is not required.
   - Call set_device("f", false) if f is not required.
   - Call set_device("y", false) if y is not required.
4. **Verify state**:
   - Confirm that only required devices (e.g., c) are on.
   - Ensure all other devices are off.
5. **Call ready()** when the target state is achieved.

## Cautions
- The exact policy for large_meeting alone is not explicitly defined in retrieved skills. Assumptions are based on patterns from similar scenarios.
- If the policy requires additional devices (e.g., a, b, d) for large_meeting, this skill may fail. Further data is needed to confirm.
- Always validate against the current observation and environment feedback, as historical data may not cover all attribute combinations.

Current observations and environment feedback always override this skill.