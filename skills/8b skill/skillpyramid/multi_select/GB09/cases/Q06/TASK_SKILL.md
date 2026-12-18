# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for a gift box based on order attributes (birthday, gift_wrap, first_order, courier, member) and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Analyze order attributes to identify required items
2. Verify shelf inventory availability for required items
3. Execute pack operations for required items
4. Seal the box when all required items are confirmed packed

## Retrieved Lessons
- **Birthday card (c):** Required only if birthday is true (not applicable here)
- **Decorative ribbon (e) & Coaster (y):** Required if gift_wrap is true (mandatory here)
- **Extra cushioning pad (f):** Required if courier is true (not applicable here)
- **Cookies (b) & Tea (a):** Required if first_order is true (not applicable here)
- **Brand sticker (x):** Required if member is true (mandatory here)
- **Tasting sample (d):** Required if gift_wrap is true (mandatory here)

## Execution Checklist
- **Check order attributes:** gift_wrap=true, member=true
- **Pack items based on conditions:**
  - Tasting sample (d) - gift_wrap required
  - Decorative ribbon (e) - gift_wrap required
  - Coaster (y) - gift_wrap required
  - Brand sticker (x) - member required
- **Verify shelf inventory:** Ensure all required items are available on the shelf
- **Execute pack operations:** Call `pack(d)`, `pack(e)`, `pack(y)`, `pack(x)`
- **Seal the box:** Call `seal()` after all required items are packed

## Cautions
- Avoid adding items not explicitly required by order attributes
- Confirm shelf inventory availability before packing
- Reserve final `seal()` call until all required items are confirmed packed
- Do not pack extra units or unnecessary items

Current observations and environment feedback always override this skill.