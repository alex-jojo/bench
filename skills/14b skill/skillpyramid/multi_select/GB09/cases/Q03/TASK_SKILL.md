# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift box packing based on order attributes (birthday, first_order, member, courier, gift_wrap).

## Possible Strategies
1. Evaluate shelf items against order attributes to determine inclusion.
2. Pack each required item exactly once.
3. Seal the box only when all required items are packed and no extras are present.

## Retrieved Lessons
- **pack-extra-cushioning-pad-for-courier**: Demonstrates conditional packing based on delivery method (courier: true → item f).
- **multi-select-gb09-r16**: Shows handling of first_order (true → items a, b) and exclusion of unneeded items (c, d, e, x, y when not explicitly required).
- **multi-select-gb09-r06**: Illustrates birthday (true → item c) and courier (true → item f) requirements.

## Execution Checklist
1. **Check order attributes**:
   - `birthday`: true → include item c (Birthday card).
   - `first_order`: true → include items a (Tea) and b (Cookies).
   - `courier`: false → exclude item f (Extra cushioning pad).
   - `gift_wrap`: false → exclude item e (Decorative ribbon).
   - `member`: true → no explicit item requirements in retrieved evidence.
2. **Pack required items**:
   - `pack("a")` (Tea)
   - `pack("b")` (Cookies)
   - `pack("c")` (Birthday card)
3. **Avoid unneeded items**:
   - Exclude d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster) based on current attributes.
4. **Seal the box**:
   - Confirm box contains exactly one unit of a, b, and c.
   - Ensure no other items are present.

## Cautions
- Do not assume item requirements based on item names alone (e.g., "Birthday card" ≠ automatic inclusion if `birthday` is false).
- Verify attribute-based conditions explicitly (e.g., `first_order` → items a and b, not all items).
- Courier delivery status (false here) may affect cushioning pad requirements (item f is excluded).
- Avoid overgeneralizing from single trajectories (e.g., item d may or may not be required for `first_order`: true, depending on other attributes).

Current observations and environment feedback always override this skill.