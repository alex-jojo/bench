# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift packaging based on order attributes (birthday, member, courier).

## Possible Strategies
Evaluate each shelf item against the current order profile attributes (birthday, member, courier) to determine inclusion. Pack exactly one unit of each required item before sealing.

## Retrieved Lessons
- **multi-select-gb02-r10**: Confirms that `f` (Extra cushioning pad) is required when `courier` is true, and `c` (Birthday card) is conditionally required for `birthday` (though not explicitly confirmed in all cases).
- **multi-select-gb02-r06**: Highlights that `f` is always required when `courier` is true, while `a` (Tea) and `b` (Cookies) are required when `first_order` is true (not applicable here).
- **multi-select-gb02-r08**: Suggests that `c` (Birthday card) is required when `birthday` is true, aligning with the current order profile.

## Execution Checklist
1. **Check order attributes**:
   - `courier: true` → Include `f` (Extra cushioning pad).
   - `birthday: true` → Include `c` (Birthday card).
   - `first_order: false` → Exclude `a` (Tea) and `b` (Cookies) unless required by other conditions (no evidence here).
   - `member: true` → No specific item linkage confirmed in retrieved skills.
2. **Pack required items**:
   - Call `pack("f")` for `courier: true`.
   - Call `pack("c")` for `birthday: true`.
3. **Seal the box**:
   - Ensure the box contains exactly one unit of `f` and `c`, and no other items.
   - Call `seal()` only when the above conditions are met.

## Cautions
- Do not assume item relevance based on names (e.g., "Birthday card" is not automatically required for all birthdays).
- Avoid including items not explicitly required by the order attributes (e.g., `a`, `b`, `x`, `y` are not required here).
- Respect the fixed packing policy even if it contradicts intuitive expectations (e.g., `c` is not always required for `birthday: true` without explicit confirmation).
- If uncertain about an item's inclusion, exclude it to avoid task failure.

Current observations and environment feedback always override this skill.