# Gift Box Packing for Birthday First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items for a birthday-first-order profile, following the store's fixed packing policy.

## Possible Strategies
1. **Attribute Analysis**: Identify required items based on order attributes (birthday: true, first_order: true).
2. **Item Selection**: Pack items according to attribute-driven rules (e.g., birthday=true requires birthday card, first_order=true requires tea, cookies, tasting sample).
3. **Quantity Control**: Ensure exactly one unit of each required item is packed.
4. **Sealing Check**: Seal only when the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Attribute-Driven Item Selection**: Use "gift-packing-procedure-based-on-order-attributes" to map order attributes to required items.
- **Birthday and First Order Requirements**: Use "multi-select-gb11-r08" to confirm that birthday=true requires birthday card (c), and first_order=true requires tea (a), cookies (b), and tasting sample (d).

## Execution Checklist
1. **Pack** `a` (Tea) if `first_order` is true.
2. **Pack** `b` (Cookies) if `first_order` is true.
3. **Pack** `d` (Tasting sample) if `first_order` is true.
4. **Pack** `c` (Birthday card) if `birthday` is true.
5. **Seal** the box after exactly one unit of each required item is packed and no extras are added.

## Cautions
- **Unresolved Items**: Items like `x` (Brand sticker) and `y` (Coaster) are unresolved and may not be required in this profile.
- **Policy Compliance**: Only pack items explicitly required by the order attributes. Do not assume items are required unless explicitly tied to the "birthday" or "first_order" attributes.
- **Sealing Conditions**: Seal only when the box contains exactly one unit of each required item and no other items.

Current observations and environment feedback always override this skill.