# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate order attributes: courier=true, gift_wrap=true, member=true, birthday=false, first_order=false
2. Apply item-attribute mappings from retrieved policies:
   - **e (Decorative ribbon)**: Required when courier=true (explicit condition)
   - **d (Tasting sample)**: Required when member=true (explicit condition)
   - **a (Tea)**: Required when courier=true (courier OR first_order condition)
3. Exclude items not tied to any true attribute (e.g., birthday card, cookies, cushioning pad, coaster)
4. Seal only when the box contains exactly the required items

## Retrieved Lessons
- **conditional-item-packing-based-on-order-attributes**: Items are included only if their inclusion condition is explicitly met
- **multi-select-gb05-r02**: Item e (ribbon) is required for courier deliveries regardless of gift_wrap status
- **multi-select-gb05-r18**: Gift_wrap=true does not directly affect item selection beyond standard attribute conditions

## Execution Checklist
- Confirm **e** (Decorative ribbon) is packed (courier=true)
- Confirm **d** (Tasting sample) is packed (member=true)
- Confirm **a** (Tea) is packed (courier=true)
- Ensure no other items are included
- Call seal() when box contains exactly [a, d, e]

## Cautions
- Do not include items not explicitly tied to true attributes
- Verify courier=true condition for tea (a) even if gift_wrap=true
- Reserve one call for seal() after confirming exact item requirements
- Avoid adding extra units or unneeded items

Current observations and environment feedback always override this skill.