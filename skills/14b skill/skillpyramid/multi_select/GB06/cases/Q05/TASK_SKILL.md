# Gift Box Policy for Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes (birthday, member, first_order, gift_wrap, courier) and pack exactly one unit of each required item.

## Possible Strategies
1. Evaluate each shelf item against conditional rules based on up to two order attributes
2. Prioritize gift_wrap requirements when true
3. Use conditional-first-order-items logic when first_order is true
4. Seal only when all required items are packed and no extraneous items are present

## Retrieved Lessons
- When gift_wrap: true, include item e (Decorative ribbon) as per multi-select-gb06-r13
- When first_order: true, include items a (Tea), b (Cookies), d (Tasting sample) via conditional-first-order-items (multi-select-gb06-r13, r16, r18)
- Avoid assuming item requirements based on item names alone (multi-select-gb06-r12)
- Verify that gift_wrap=true may require ribbon (e) but not birthday card (c) when birthday=false (multi-select-gb06-r13)

## Execution Checklist
1. Parse order attributes from current profile:
   - birthday: false
   - member: false
   - first_order: false
   - gift_wrap: true
   - courier: false

2. Evaluate item requirements:
   - Include e (Decorative ribbon) because gift_wrap: true
   - Exclude a, b, d because first_order: false
   - Exclude c because birthday: false
   - Exclude f, x, y as no attributes require them

3. Pack items:
   - Call pack("e") to add Decorative ribbon

4. Seal the box:
   - Confirm box contains exactly [e]
   - Call seal() when all requirements are met

## Cautions
- Do not assume item requirements based on item names alone
- Gift_wrap=true may require ribbon (e) but not birthday card (c) when birthday=false
- First_order=false may exclude special membership items
- Courier delivery (courier: true) may require extra cushioning (f) but this is unconfirmed

Current observations and environment feedback always override this skill.