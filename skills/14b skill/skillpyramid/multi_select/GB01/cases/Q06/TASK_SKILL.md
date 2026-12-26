# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to conditional rules based on order attributes (birthday, gift_wrap, member, first_order, courier) and ensure exactly one unit of each required item is included.

## Possible Strategies
1. Use conditional-item-inclusion to handle items c, e, and f based on order attributes.
2. Check for combinations of attributes (e.g., member + first_order) to determine inclusion of a and b.
3. Avoid adding items not explicitly required by the order profile or conditional rules.

## Retrieved Lessons
- **conditional-item-inclusion**: Automatically includes c (Birthday card) if `birthday` is true, e (Decorative ribbon) if `gift_wrap` is true, and f (Extra cushioning pad) if `courier` is true.
- **multi-select-gb01-r12**: Packs a (Tea) and b (Cookies) if `first_order` and `member` are both true.
- **multi-select-gb01-r18**: Avoids adding a and b unless confirmed by additional examples beyond the current profile.

## Execution Checklist
1. Confirm order attributes: `birthday` is false, `gift_wrap` is true, `member` is true, `first_order` is false, `courier` is false.
2. Use conditional-item-inclusion to include e (Decorative ribbon) due to `gift_wrap` being true.
3. Do not include a or b because `first_order` is false (even though `member` is true).
4. Do not include c, f, or other items as their conditions are not met.
5. Seal the box only when exactly one unit of e is present and no other items.

## Cautions
- Do not assume item inclusion based on item names matching order attributes (e.g., "gift wrap" does not automatically include a gift card).
- Verify that each item is evaluated against up to two relevant attributes as per the policy.
- Avoid adding items not explicitly required by the order profile or conditional rules (e.g., a, b, c, f, x, y are not needed here).

Current observations and environment feedback always override this skill.