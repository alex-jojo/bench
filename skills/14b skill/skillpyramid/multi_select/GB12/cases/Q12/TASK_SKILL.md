# Gift Box Attribute Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (birthday, first_order, courier, gift_wrap) using a fixed policy that may require items based on up to two attributes, then seal the box.

## Possible Strategies
1. Use attribute-based inclusion rules to determine required items:
   - Include `c` (Birthday card) if `birthday` is true
   - Include `e` (Decorative ribbon) if `gift_wrap` is true
   - Include `f` (Extra cushioning pad) if `courier` is true
   - Include `a` (Tea) and `b` (Cookies) if `first_order` is true
   - Include `d` (Tasting sample) if `first_order` and `courier` are both true
2. Pack exactly one unit of each required item using `pack(item)`
3. Seal the box only when all required items are present and no extras exist using `seal()`

## Retrieved Lessons
- **attribute-based-item-inclusion-checks-and-sealing**: Strict validation of required items and sealing ensures only items explicitly covered by attribute rules are included, and sealing occurs only after all requirements are met.
- **multi-select-gb12-r09**: Attribute-based inclusion checks for order profiles demonstrate how to evaluate order attributes to determine required items (e.g., `f` for `courier=true`, `c` for `birthday=true`).

## Execution Checklist
1. Evaluate order attributes:
   - `birthday=true` → Include `c` (Birthday card)
   - `gift_wrap=true` → Include `e` (Decorative ribbon)
   - `courier=true` → Include `f` (Extra cushioning pad)
   - `first_order=true` → Include `a` (Tea) and `b` (Cookies)
   - `first_order=true` and `courier=true` → Include `d` (Tasting sample)
2. Pack each required item exactly once using `pack(item)`
3. Ensure no unneeded items (e.g., `x`, `y`, `g`) are included in the box
4. Call `seal()` only when the box contains exactly one unit of each required item (`a`, `b`, `c`, `d`, `e`, `f`) and no extras

## Cautions
- Do not assume items are required based on name matches (e.g., "Birthday card" is only required if `birthday=true`)
- Ensure no extra copies of required items are packed
- Verify all required items are included before sealing
- If `action_space` is unavailable, prioritize state checks over concrete commands

Current observations and environment feedback always override this skill.