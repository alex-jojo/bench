# Gift Box Packing for Profile-04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders where `birthday` is true, `member` is true, and `courier` is true, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Identify required items based on profile attributes (`birthday`, `member`, `courier`).
2. Pack each required item exactly once.
3. Verify no extraneous items are included.
4. Seal the box after all required items are added.

## Retrieved Lessons
- **multi-select-gb08-r07**: Confirmed that `a` (Tea) and `b` (Cookies) are required when `first_order` is true, but this skill adapts the rule to include them unconditionally for `member: true` profiles.
- **multi-select-gb08-r10**: Established that `a`, `b`, and `f` (Extra cushioning pad) are required for `courier: true` and `member: true` profiles, with `c` (Birthday card) required when `birthday: true`.
- **multi-select-gb08-r16**: Reinforced the need to include exactly one unit of each required item and exclude all others.

## Execution Checklist
1. **Pack `a` (Tea)**: Required for `member: true` profiles (confirmed in R10).
2. **Pack `b` (Cookies)**: Required for `member: true` profiles (confirmed in R10).
3. **Pack `c` (Birthday card)**: Required when `birthday: true` (confirmed in R10 and R16).
4. **Pack `f` (Extra cushioning pad)**: Required when `courier: true` (confirmed in R10).
5. **Avoid packing** `d`, `e`, `x`, or `y` (no evidence of requirement for this profile).
6. **Seal** the box only after confirming all four required items are present once and no extras are included.
7. **Reserve one call** for sealing to ensure compliance with the 12-call limit.

## Cautions
- Do not add unneeded items like `d` (Tasting sample) or `e` (Decorative ribbon) unless explicitly required by the profile.
- Ensure exactly one unit of each required item is packed (no duplicates).
- Respect the 12-call limit by avoiding unnecessary actions.
- If `task_success` fails, review whether all required items were included and no extras were added.

Current observations and environment feedback always override this skill.