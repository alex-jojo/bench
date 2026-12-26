# Gift Box Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven packing of gift boxes based on order attributes (birthday, member, courier, gift_wrap, first_order). Determines required items using conditional logic and packs exactly one unit of each required item.

## Possible Strategies
1. **Core Items**: Always include a (Tea) and b (Cookies) as foundational components
2. **Conditional Items**:
   - Include c (Birthday card) when birthday is true
   - Include f (Extra cushioning pad) when courier is true
   - Include e (Decorative ribbon) when gift_wrap is true
   - Include d (Tasting sample) when gift_wrap is true
   - Include x (Brand sticker) when member and first_order are both true
3. **Validation**:
   - Ensure no unneeded items are packed (e.g., y Coaster)
   - Confirm exact quantities for all required items
4. **Sealing**: Finalize the box only when it contains precisely the required items with no extras

## Retrieved Lessons
- **Core Items**: a (Tea) and b (Cookies) are always required (attribute-driven-item-inclusion)
- **Birthday Condition**: c (Birthday card) is required when birthday is true (multi-select-gb03-r11)
- **Courier Condition**: f (Extra cushioning pad) is required when courier is true (multi-select-gb03-r09)
- **Gift Wrap Conditions**: e (Ribbon) and d (Tasting sample) are required when gift_wrap is true (multi-select-gb03-r13)
- **Member/First Order**: x (Brand sticker) may be required when member and first_order are both true (multi-select-gb03-r13)
- **Avoid Unneeded Items**: y (Coaster) is unneeded when gift_wrap is false (multi-select-gb03-r09)

## Execution Checklist
1. **Check Order Attributes**: birthday=true, member=true, courier=true, gift_wrap=false, first_order=false
2. **Pack Required Items**:
   - Always pack a (Tea) and b (Cookies)
   - Pack c (Birthday card) due to birthday=true
   - Pack f (Extra cushioning pad) due to courier=true
   - Do not pack e (Ribbon), d (Tasting sample), or y (Coaster) since gift_wrap=false
   - Do not pack x (Brand sticker) as first_order=false
3. **Verify Quantity**: Ensure exactly one unit of each required item (a, b, c, f)
4. **Seal Box**: Call seal() when box contains exactly [a, b, c, f] with no extras

## Cautions
- Avoid packing unneeded items like y (Coaster) when gift_wrap is false
- Do not remove items once packed (items cannot be removed)
- Confirm all required items are included before sealing
- This framework assumes attribute-based rules from retrieved skills; verify conditions for each item
- If gift_wrap were true, additional items (e, d) would be required

Current observations and environment feedback always override this skill.