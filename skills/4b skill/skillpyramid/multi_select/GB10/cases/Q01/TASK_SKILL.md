# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a procedural schema for determining which items to pack based on customer order attributes like birthday, first_order, gift_wrap, courier, and member.

## Possible Strategies
1. **Evaluate order attributes** to identify required items:
   - Always required: a (Tea), b (Cookies)
   - Conditional requirements:
     - c (Birthday card) if birthday is true
     - e (Decorative ribbon) and f (Extra cushioning pad) if gift_wrap is true
     - d (Tasting sample) if courier is true
     - x (Brand sticker) if member is true
     - y (Coaster) if first_order is true
2. **Pack exactly one unit of each required item** based on attribute conditions.
3. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Always required items**: a (Tea), b (Cookies) are required regardless of other attributes.
- **Conditional items**: Only include items based on explicitly true attributes.
- **Sealing policy**: Seal only when all required items are present and no extras are included.

## Execution Checklist
- Check order attributes for required items.
- Pack a (Tea) and b (Cookies) as they are always required.
- Avoid packing items not explicitly required by attribute conditions.
- Seal the box only after confirming it contains exactly one unit of each required item and no others.

## Cautions
- Assumes attributes directly map to item requirements; overrides policy if attributes conflict with shelf availability.
- In this profile (all attributes false), only a and b are required.
- Do not include items like d (Tasting sample) unless courier is true, which is false here.
- Ensure no extra items are added beyond required ones.