# Gift Box Attribute-Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes (birthday, first_order) and pack exactly one unit of each required shelf item before sealing.

## Possible Strategies
1. **Core Items**: Always include a (Tea) and b (Cookies) as foundational components.
2. **Birthday Requirement**: Add c (Birthday card) when `birthday` is true.
3. **First Order Requirement**: Add d (Tasting sample) when `first_order` is true.
4. **Validation**: Ensure no unneeded items are packed (e.g., e, f, y).
5. **Sealing**: Finalize the box only when it contains precisely the required items with no extras.

## Retrieved Lessons
- **Core Items**: a (Tea) and b (Cookies) are always required (attribute-driven-item-inclusion).
- **Birthday Rule**: c (Birthday card) is required when `birthday` is true (multi-select-gb03-r11).
- **First Order Rule**: d (Tasting sample) is required when `first_order` is true (multi-select-gb03-r09).
- **Exclusion Rule**: Avoid items like e (Ribbon), f (Cushioning), y (Coaster) unless explicitly tied to attributes (multi-select-gb03-r13).

## Execution Checklist
- **Confirm Attributes**: Verify `birthday` and `first_order` are true.
- **Pack Items**: 
  - Call `pack("a")` for Tea (always required)
  - Call `pack("b")` for Cookies (always required)
  - Call `pack("c")` for Birthday card (birthday = true)
  - Call `pack("d")` for Tasting sample (first_order = true)
- **Validate Box**: Ensure no extra items (e.g., y) are included.
- **Seal Box**: Call `seal()` only when the box contains exactly a, b, c, d with no duplicates or omissions.

## Cautions
- **Attribute Conflicts**: If multiple rules apply, prioritize explicit attribute ties (e.g., first_order > gift_wrap).
- **Unresolved Items**: Items like e (Ribbon) or y (Coaster) may require additional testing for edge cases.
- **Sealing Condition**: Never seal until the box contains exactly the required items (no extras, no omissions).

Current observations and environment feedback always override this skill.