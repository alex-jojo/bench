# Gift Box Packing by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift wrapping based on order attributes and execute precise packing according to store policy.

## Possible Strategies
1. Analyze order attributes (birthday, gift_wrap, first_order, member, courier)
2. Apply conditional rules to identify required items:
   - `member` = true → include Tea (a) and Cookies (b)
   - `first_order` = true → include Tasting sample (d)
   - `birthday` = true → include Birthday card (c)
   - `gift_wrap` = true → include Decorative ribbon (e)
   - `courier` = true → include Extra cushioning pad (f)
3. Pack exactly one unit of each required item
4. Seal the box when it contains only required items

## Retrieved Lessons
- **Conditional Item Inclusion**: Use attribute-based rules from "conditional-item-inclusion-based-on-order-attributes" to determine core items
- **Courier Requirement**: Include Extra cushioning pad (f) for courier delivery (from multi-select-gb12-r15)
- **First Order Bonus**: Add Tasting sample (d) for first_order customers (from multi-select-gb12-r05)
- **Gift Wrap Essentials**: Include Decorative ribbon (e) when gift_wrap is true (from conditional-item-inclusion-based-on-order-attributes)

## Execution Checklist
- **Verify Attributes**: Confirm birthday, gift_wrap, first_order, member, and courier are all true
- **Pack Required Items**:
  - Pack Tea (a)
  - Pack Cookies (b)
  - Pack Birthday card (c)
  - Pack Tasting sample (d)
  - Pack Decorative ribbon (e)
  - Pack Extra cushioning pad (f)
- **Seal Box**: Call seal() only after confirming the box contains exactly these six items and no others

## Cautions
- Courier delivery always requires Extra cushioning pad (f) regardless of other factors
- First_order customers receive Tasting sample (d) as a bonus
- Never include Brand sticker (x) or Coaster (y) unless explicitly required by other rules
- Reserve one call to seal the box after all required items are packed

Current observations and environment feedback always override this skill.