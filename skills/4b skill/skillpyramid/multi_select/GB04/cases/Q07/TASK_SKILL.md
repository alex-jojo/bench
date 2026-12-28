# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that abstracts the common logic of determining which items to pack based on order attributes, ensuring the box contains exactly the required items for the given order profile.

## Possible Strategies
1. Evaluate each order attribute to determine required items:
   - If `birthday` is true, pack `c` (Birthday card)
   - If `gift_wrap` is true, pack `a` (Tea), `b` (Cookies), `e` (Decorative ribbon), `f` (Extra cushioning pad)
   - If `member` is true, pack `x` (Brand sticker)
2. Combine all required items from the above conditions
3. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Abstract policy linking attributes to required items (birthday → c, gift_wrap → a/b/e/f, member → x).
- **multi-select-gb04-r18**: Confirms `a`, `b`, and `c` are required when `birthday` and `gift_wrap` are true.
- **multi-select-gb04-r20**: Explicitly ties `a`, `b`, and `f` to `gift_wrap`, while `c` is tied to `birthday`.

## Execution Checklist
- **Check** if `birthday` is true → pack `c` (Birthday card)
- **Check** if `gift_wrap` is true → pack `a` (Tea), `b` (Cookies), `e` (Decorative ribbon), `f` (Extra cushioning pad)
- **Check** if `member` is true → pack `x` (Brand sticker)
- **Verify** the box contains exactly one unit of each required item (a, b, c, e, f, x)
- **Seal** the box only when the above condition is met

## Cautions
- The policy is fixed and does not change based on external factors.
- Items are only packed if explicitly required by the attributes.
- Conflicts between skills (e.g., `multi-select-gb04-r18` vs. `multi-select-gb04-r20`) must be resolved by prioritizing the most specific attribute rules.
- Do not assume items are required based on attribute names alone; follow the fixed packing policy.
- The current profile (birthday: true, gift_wrap: true, member: true) requires exactly the items listed above.