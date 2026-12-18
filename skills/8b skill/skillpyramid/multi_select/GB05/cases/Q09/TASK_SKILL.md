# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditionally pack gift items based on order attributes (birthday, gift_wrap, first_order, member, courier) using a reusable conditional logic framework. Ensure the final box contains exactly one unit of every required item and no unneeded items.

## Possible Strategies
1. Evaluate order attributes: birthday=true, gift_wrap=true, first_order=true, member=true, courier=true
2. Apply conditional rules from retrieved skills:
   - Pack **c (Birthday card)** when birthday is true
   - Pack **e (Decorative ribbon)** when courier is true
   - Pack **b (Cookies)** when first_order is true
   - Pack **d (Tasting sample)** when member is true
   - Pack **a (Tea)** when courier or first_order is true
3. Verify no additional items are included beyond those specified by the conditions
4. Seal the box only when all required items are included

## Retrieved Lessons
- **conditional-item-packing-based-on-order-attributes**: Use attribute-based conditional logic for item inclusion
- **multi-select-gb05-r02**: Follow specific item-attribute mappings (c→birthday, e→courier, b→first_order, d→member, a→courier/first_order)
- **multi-select-gb05-r18**: Prioritize gift_wrap conditions but defer to attribute-specific rules

## Execution Checklist
- **Verify attributes**: birthday=true, gift_wrap=true, first_order=true, member=true, courier=true
- **Pack items**:
  - pack("c") - Birthday card (birthday=true)
  - pack("e") - Decorative ribbon (courier=true)
  - pack("b") - Cookies (first_order=true)
  - pack("d") - Tasting sample (member=true)
  - pack("a") - Tea (courier=true or first_order=true)
- **Seal box**: seal() - Only when box contains exactly [a, b, c, d, e]

## Cautions
- Do not include items f (Extra cushioning pad) or y (Coaster) as their conditions are not explicitly defined
- Ensure no item is packed unless its inclusion condition is explicitly met
- Reserve one call (seal()) for final step
- Verify the box contains exactly one unit of each required item before sealing

Current observations and environment feedback always override this skill.