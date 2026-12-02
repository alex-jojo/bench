# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on customer order attributes and seal the box when complete.

## Possible Strategies
1. **Evaluate order attributes** to determine required items:
   - Always required: a (Tea), b (Cookies)
   - Conditional requirements: e (Decorative ribbon) and f (Extra cushioning pad) if gift_wrap is true
2. **Pack exactly one unit of each required item** based on attribute conditions.
3. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- Always pack a (Tea) and b (Cookies) regardless of attributes.
- When gift_wrap is true, include e (Decorative ribbon) and f (Extra cushioning pad).
- Avoid packing items not explicitly required by attribute conditions.
- Only seal when all required items are present.

## Execution Checklist
1. Confirm order attributes: birthday=false, member=false, first_order=false, gift_wrap=true, courier=false.
2. Identify required items:
   - a (Tea) and b (Cookies) are always required.
   - e (Decorative ribbon) and f (Extra cushioning pad) are required because gift_wrap is true.
3. Pack one unit of each required item (a, b, e, f).
4. Seal the box only after confirming it contains exactly one unit of each required item and no others.

## Cautions
- Policy applies to each item individually; only two attributes may influence any item.
- gift_wrap=true requires wrapping-related items (e and f).
- Do not include items not explicitly required by attribute conditions.
- Current observations and environment feedback always override this skill.