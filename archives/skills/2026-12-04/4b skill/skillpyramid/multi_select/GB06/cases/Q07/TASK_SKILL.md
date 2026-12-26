# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on customer order attributes (birthday, member, gift_wrap) and seal the box.

## Possible Strategies
1. Evaluate order attributes (birthday, member, gift_wrap) to determine required items.
2. Apply attribute-specific rules to identify required items:
   - a (Tea): Required if member is true.
   - c (Birthday card): Required if birthday is true.
   - e (Decorative ribbon): Required if gift_wrap is true.
   - x (Brand sticker): Required if member is true.
   - y (Coaster): Required if gift_wrap is true.
3. Pack one unit of each required item.
4. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Maps attributes to required items (e.g., member → a, x; birthday → c; gift_wrap → e, y).
- **attribute-driven-gift-packing**: Framework for evaluating attributes and packing items dynamically.
- **gift-packing-attribute-mapping**: Defines rules for item inclusion based on attribute combinations.

## Execution Checklist
1. Confirm order attributes: birthday = true, member = true, gift_wrap = true.
2. Identify required items:
   - a (Tea): Required by member.
   - c (Birthday card): Required by birthday.
   - e (Decorative ribbon): Required by gift_wrap.
   - x (Brand sticker): Required by member.
   - y (Coaster): Required by gift_wrap.
3. Pack one unit of each required item using `pack(item)`.
4. Verify the box contains exactly one unit of each required item.
5. Seal the box using `seal()` only when the box meets the criteria.

## Cautions
- Ensure no extra items are packed (e.g., b, d, f are not required here).
- Verify attribute conditions before packing (e.g., courier = false, first_order = false).
- Follow the packing policy strictly: no item can be removed once packed.
- If attribute combinations are unclear, prioritize rules from "gift-packing-based-on-order-attributes".
- Current environment feedback always overrides this skill.