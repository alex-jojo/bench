# Gift Box Packing by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box following fixed packing rules.

## Possible Strategies
1. Identify required items using attribute-based rules
2. Pack one unit of each required item
3. Verify no unneeded items are included
4. Seal the box when all required items are present

## Retrieved Lessons
- **Courier requirement**: Always pack item `f` (Extra cushioning pad) when `courier` is true ([pack-f-if-courier](#pack-f-if-courier))
- **Birthday requirement**: Include item `c` (Birthday card) when `birthday` is true (observed in multiple profiles)
- **First order requirements**: Include items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) when `first_order` is true (confirmed in R02 and R11)
- **Member requirement**: Include items `a` (Tea) and `b` (Cookies) when `member` is true (confirmed in R02 and R11)
- **Gift wrap requirement**: Include item `e` (Decorative ribbon) when `gift_wrap` is true (confirmed in R14 and R11)

## Execution Checklist
1. **Verify attributes**: Confirm `birthday`, `courier`, `first_order`, `gift_wrap`, and `member` are all true
2. **Pack required items**:
   - Call `pack("c")` for Birthday card (birthday: true)
   - Call `pack("e")` for Decorative ribbon (gift_wrap: true)
   - Call `pack("f")` for Extra cushioning pad (courier: true)
   - Call `pack("a")` for Tea (first_order: true and member: true)
   - Call `pack("b")` for Cookies (first_order: true and member: true)
   - Call `pack("d")` for Tasting sample (first_order: true)
3. **Seal the box**: Call `seal()` after confirming all required items are present (no extras, no omissions)

## Cautions
- Do not include items `x` (Brand sticker) or `y` (Coaster) as they are not required under these attributes
- Ensure exactly one unit of each required item is packed
- Reserve one call to seal the box after all items are packed
- The final box must contain only required items with no duplicates or omissions

Current observations and environment feedback always override this skill.