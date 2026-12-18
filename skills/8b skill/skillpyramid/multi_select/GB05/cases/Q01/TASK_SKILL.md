# Gift Box Packing Based on Order Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate order attributes (birthday, member, first_order, gift_wrap, courier)
2. Identify required items based on attribute combinations:
   - Birthday card (c) requires birthday=true
   - Decorative ribbon (e) requires courier=true
   - Cookies (b) requires first_order=true
   - Tasting sample (d) requires member=true
   - Tea (a) requires courier=true or first_order=true
3. Pack exactly one unit of each required item
4. Seal when the box contains exactly the required items and no extras

## Retrieved Lessons
- Items are tied to at most two attributes (conditional-item-packing-based-on-order-attributes)
- Only pack items explicitly linked to attributes (multi-select-gb05-r02)
- Verify no extras or omissions in the final box (multi-select-gb05-r20)

## Execution Checklist
- Check order attributes: birthday=false, member=false, first_order=false, gift_wrap=false, courier=false
- Determine required items:
  - Birthday card (c) ❌ (birthday=false)
  - Decorative ribbon (e) ❌ (courier=false)
  - Cookies (b) ❌ (first_order=false)
  - Tasting sample (d) ❌ (member=false)
  - Tea (a) ❌ (courier=false and first_order=false)
- Pack no items (since no attributes are true)
- Seal the box when empty (no required items)

## Cautions
- No items are required when all order flags are false
- Avoid packing items not explicitly tied to attributes
- Sealing requires precise verification of empty box
Current observations and environment feedback always override this skill.