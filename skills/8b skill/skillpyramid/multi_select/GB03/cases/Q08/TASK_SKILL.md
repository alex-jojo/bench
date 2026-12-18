# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes, pack exactly one unit of each, and seal the box.

## Possible Strategies
1. Analyze order attributes (member, courier, birthday, gift_wrap, first_order)
2. Identify required shelf items based on attribute combinations
3. Pack exactly one unit of each required item
4. Seal the box with no extraneous items

## Retrieved Lessons
- **Item a (Tea):** Required if `member` is true (confirmed by multi-select-gb03-r07)
- **Item b (Cookies):** Required if `first_order` is false (confirmed by multi-select-gb03-r07)
- **Item f (Extra cushioning pad):** Required if `courier` is true (confirmed by multi-select-gb03-r12)
- **Items c, d, e, x, y:** Not required under current profile (no evidence supports their inclusion)

## Execution Checklist
- **Check member status:** True → Pack item a
- **Check first_order status:** False → Pack item b
- **Check courier status:** True → Pack item f
- **Verify no other items are included**
- **Call seal() when box contains exactly a, b, f**

## Cautions
- Assumes fixed policy; requires careful attribute mapping to items
- No evidence supports inclusion of c, d, e, x, y under current profile
- Ensure no extraneous items are added before sealing

Current observations and environment feedback always override this skill.