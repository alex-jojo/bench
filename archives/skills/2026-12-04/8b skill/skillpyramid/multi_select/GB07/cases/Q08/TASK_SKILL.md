# Gift Box Packing Conditional Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes (gift_wrap, first_order, courier), pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Evaluate order attributes: courier=true, first_order=true, gift_wrap=true
2. Apply conditional rules:
   - Include item e (Decorative ribbon) for gift_wrap=true
   - Include item f (Extra cushioning pad) for courier=true
   - Include items a (Tea) and b (Cookies) for first_order=true
3. Exclude items not required by any attribute (d, x, y)
4. Pack exactly one unit of each required item
5. Seal the box with no extraneous items

## Retrieved Lessons
- **Item e (Decorative ribbon)**: Required for gift_wrap=true (confirmed by R13 evidence)
- **Item f (Extra cushioning pad)**: Required for courier=true (confirmed by R03 evidence)
- **Items a (Tea) and b (Cookies)**: Required for first_order=true (confirmed by R03 and R18 evidence)
- **Items d, x, y**: Never required in this profile (confirmed by R18 and R07 evidence)

## Execution Checklist
- **Check order attributes**: courier=true, first_order=true, gift_wrap=true
- **Pack item e** (Decorative ribbon) for gift_wrap=true
- **Pack item f** (Extra cushioning pad) for courier=true
- **Pack item a** (Tea) for first_order=true
- **Pack item b** (Cookies) for first_order=true
- **Verify box contains only** a, b, e, f (no extras, no omissions)
- **Call seal()** when box contains exactly the required items

## Cautions
- Assume fixed packing policy from historical records
- Avoid adding extra items even if packing order attributes suggest them
- Verify attribute combinations against conditional rules
- Do not include items d, x, y unless explicitly required by other attributes

Current observations and environment feedback always override this skill.