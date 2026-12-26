# Gift Box Policy Adapter

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing policy execution for orders with specific attributes (birthday, courier, first_order, gift_wrap, member).

## Possible Strategies
Determine required items based on order attributes using predefined policy rules, pack each once, and seal the box.

## Retrieved Lessons
- **multi-select-gb05-r15**: Birthday cards (c) are required when `birthday` is true. Tasting samples (d) are required when `courier` is true. Brand stickers (x) are excluded when `gift_wrap` is false.
- **multi-select-gb05-r17**: Tea (a) and cookies (b) are required when `member` is true. Birthday cards (c) are excluded when `birthday` is false.
- **multi-select-gb05-r12**: Birthday cards (c) are required when `birthday` is true. Decorative ribbons (e) may be included with birthday-specific policies.
- **multi-select-gb05-r10**: Tea (a) and cookies (b) are always required. Extra cushioning pads (f) may be required for `courier` deliveries.
- **multi-select-gb05-r08**: Decorative ribbons (e) are required when `gift_wrap` is true. Extra cushioning pads (f) are required when `courier` is true.

## Execution Checklist
1. Pack **a (Tea)** and **b (Cookies)** first - always required items.
2. Pack **c (Birthday card)** if `birthday` is true.
3. Pack **d (Tasting sample)** if `courier` is true.
4. Pack **e (Decorative ribbon)** if `gift_wrap` is true.
5. Pack **f (Extra cushioning pad)** if `courier` is true.
6. Avoid packing **x (Brand sticker)** unless `gift_wrap` is true.
7. Avoid packing **y (Coaster)** unless explicitly required by unobserved conditions.
8. Seal the box only when it contains exactly one unit of **a, b, c, d, e, f** and no other items.

## Cautions
- Policy rules may not align with intuitive expectations; must strictly follow attribute-to-item mappings even if they seem counterintuitive.
- Do not assume items are required simply because their names match order attributes (e.g., "Birthday card" is not automatically required for all orders).
- Courier delivery (`courier: true`) may require multiple items (d, e, f) but this must be verified against policy rules.
- Always verify item requirements against multiple retrieved skill patterns rather than relying on single examples.

Current observations and environment feedback always override this skill.