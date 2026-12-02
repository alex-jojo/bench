# Conditional Gift Packing Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for a gift box using order attributes (birthday, member, first_order, gift_wrap, courier) and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Evaluate each shelf item against order attributes using conditional rules.
2. Pack one unit of each required item based on attribute combinations.
3. Seal the box only after confirming all required items are included and no extras are present.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-attributes**: Use attribute-driven logic to determine item inclusion.
- **multi-select-gb04-r10**: Include 'x' (Brand sticker) when `first_order` is true.
- **multi-select-gb04-r11**: Include 'd' (Tasting sample) and 'y' (Coaster) when `courier` is true.
- **multi-select-gb04-r15**: Include 'a' (Tea) when `first_order` or `member` is true.
- **multi-select-gb04-r16**: Exclude items not explicitly required by attribute conditions.

## Execution Checklist
1. **Check order attributes**: birthday=true, member=true, first_order=true, gift_wrap=true, courier=true.
2. **Pack required items**:
   - **a (Tea)**: Pack if `first_order` or `member` is true (both are true).
   - **b (Cookies)**: Pack if `first_order` or `member` is true (both are true).
   - **c (Birthday card)**: Pack if `birthday` is true (it is).
   - **d (Tasting sample)**: Pack if `gift_wrap` is true (it is).
   - **e (Decorative ribbon)**: Pack if `gift_wrap` is true (it is).
   - **f (Extra cushioning pad)**: Pack if `courier` is true (it is).
   - **x (Brand sticker)**: Pack if `first_order` is true (it is).
   - **y (Coaster)**: Pack if `courier` is true (it is).
3. **Verify box contents**: Ensure exactly one unit of each required item (a, b, c, d, e, f, x, y) and no extras.
4. **Seal the box**: Call `seal()` only after confirming the box meets the criteria.

## Cautions
- **Attribute prioritization**: If multiple conditions apply, prioritize rules from higher-relevance skills (e.g., `first_order` overrides `gift_wrap` for 'x').
- **Avoid extras**: Do not pack items not specified in conditional rules (e.g., 'b' and 'd' are optional in some profiles but required here).
- **Sealing timing**: Reserve one call to seal; do not seal until all required items are confirmed in the box.