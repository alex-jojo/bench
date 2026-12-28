# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that abstracts the common logic of determining which items to pack based on order attributes, ensuring the box contains exactly the required items for the given order profile.

## Possible Strategies
1. Evaluate order attributes to identify required items:
   - If `birthday` is true, pack `c` (Birthday card)
   - If `first_order` is true, pack `a` (Tea), `b` (Cookies), `d` (Tasting sample)
   - If `gift_wrap` is true, pack `a` (Tea), `b` (Cookies), `f` (Extra cushioning pad), `e` (Decorative ribbon)
   - If `member` is true, pack `x` (Brand sticker)
2. Combine all required items from the above conditions
3. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- **multi-select-gb04-r18**: For first_order, pack `a`, `b`, and `d`. For birthday, pack `c`.
- **multi-select-gb04-r20**: If gift_wrap is true, pack `a`, `b`, and `f`. However, since gift_wrap is false here, these items are not required.
- **multi-select-gb04-r03**: Always pack `a` and `b` regardless of other attributes. This aligns with the first_order requirement.

## Execution Checklist
1. Check if `birthday` is true → pack `c` (Birthday card)
2. Check if `first_order` is true → pack `a` (Tea), `b` (Cookies), `d` (Tasting sample)
3. Check if `gift_wrap` is true → do not pack `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), or `y` (Coaster)
4. Pack exactly one unit of each required item (`a`, `b`, `c`, `d`)
5. Seal the box only when it contains exactly one unit of each required item and no others

## Cautions
- Do not assume gift_wrap is required if marked No. Verify item requirements against up to two attributes.
- Avoid adding unneeded items like `e`, `f`, `x`, or `y` unless explicitly required by the attributes.
- The policy is fixed and does not change based on external factors. Items are only packed if explicitly required by the attributes.
- The sealed box must contain exactly the items determined by the attribute conditions, with no extra or missing items.
- Current observations and environment feedback always override this skill.