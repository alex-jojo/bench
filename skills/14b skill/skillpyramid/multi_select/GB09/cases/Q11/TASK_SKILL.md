# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items based on order attributes (courier, gift_wrap, member) using verified rules from historical data and reusable skills.

## Possible Strategies
1. Use the `pack-extra-cushioning-pad-for-courier` skill to include item f when courier delivery is requested.
2. Avoid items with no evidence of reward (e.g., y, d, e, x) unless explicitly required by order attributes.
3. Seal only when exactly one unit of every required item is present and no extras.

## Retrieved Lessons
- **pack-extra-cushioning-pad-for-courier**: Confirms courier delivery requires item f (Extra cushioning pad).
- **multi-select-gb09-r07**: Suggests avoiding untested items (y, d, e, x) and verifying required items through historical evidence.
- **multi-select-gb09-r19**: Indicates birthday-specific rules (not applicable here) and exclusion of d when birthday is true.
- **multi-select-gb09-r06**: Highlights the need to confirm item c (Birthday card) when birthday is true (not applicable here).

## Execution Checklist
1. **Check order attributes**:
   - `courier: true` → Pack item f (Extra cushioning pad) via `pack-extra-cushioning-pad-for-courier`.
   - `birthday: false` → Exclude item c (Birthday card).
   - `first_order: false` → Exclude items a (Tea) and b (Cookies) unless explicitly required.
   - `gift_wrap: true` → No direct evidence for additional items; avoid assumptions.
   - `member: true` → No explicit item requirements in retrieved skills.

2. **Pack items**:
   - Use `pack(f)` to include the extra cushioning pad for courier delivery.
   - Avoid items y, d, e, x unless there is explicit evidence of requirement (none in this case).

3. **Seal the box**:
   - Ensure the box contains exactly one unit of item f and no other items.
   - Use `seal()` only when the box meets the criteria.

## Cautions
- Do not assume items are required based on name matching attributes (e.g., "gift wrap" ≠ item e).
- Verify all required items through historical evidence and retrieved skills, not assumptions.
- Avoid including items with no evidence of reward (e.g., y, d, e, x) unless explicitly required.
- Ensure the box is sealed only after confirming exact item counts and no extras.

Current observations and environment feedback always override this skill.