# Conditional Gift Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with birthday=true and first_order=true attributes, then seal the box.

## Possible Strategies
1. Check birthday and first_order attributes
2. Select required items based on attributes:
   - Birthday card (c) required if birthday=true
   - Cookies (b) required if first_order=true
   - Tea (a) required if first_order=true
3. Pack one unit of each required item
4. Seal the box with exactly the required items

## Retrieved Lessons
- From conditional-item-packing-based-on-order-attributes: Items are tied to at most two attributes and must be included if their inclusion condition is explicitly met
- From multi-select-gb05-r02: Birthday card (c) required for birthday=true, Cookies (b) for first_order=true, Tea (a) for courier or first_order=true
- From multi-select-gb05-r14: First_order=true requires Tea (a) and Cookies (b), birthday=true requires Birthday card (c)

## Execution Checklist
- Check order attributes: birthday=true, first_order=true
- Pack item c (Birthday card) for birthday=true
- Pack item b (Cookies) for first_order=true
- Pack item a (Tea) for first_order=true
- Verify box contains exactly [a, b, c] before sealing
- Reserve one call to seal the box

## Cautions
- Do not include items not explicitly tied to birthday or first_order attributes
- Ensure no extra items are packed
- Verify attribute-based selection matches policy
- Seal only when box contains exactly the required items

Current observations and environment feedback always override this skill.