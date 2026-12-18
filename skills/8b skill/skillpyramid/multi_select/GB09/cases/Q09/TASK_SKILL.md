# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift box packing based on order attributes (birthday, gift_wrap, first_order, courier, member) and execute the packing sequence with exact item quantities.

## Possible Strategies
1. **Attribute Mapping**: Use resolved conditions from gift-box-packing-rules to identify required items
2. **Item Verification**: Confirm each item's requirement against current order attributes
3. **Sequential Packing**: Execute pack operations for required items in any order
4. **Final Sealing**: Call seal() only when box contains exactly one unit of every required item

## Retrieved Lessons
- **Birthday card (c)**: Required when birthday=true (confirmed across multiple historical records)
- **Decorative ribbon (e) & Coaster (y)**: Required when gift_wrap=true (confirmed in multiple records)
- **Extra cushioning pad (f)**: Required when courier=true (confirmed in historical records)
- **Cookies (b) & Tea (a)**: Required when first_order=true (confirmed in multiple records)
- **Brand sticker (x)**: Required when member=true (confirmed in historical records)
- **Tasting sample (d)**: Required when gift_wrap=true (confirmed but requires verification)

## Execution Checklist
- **Verify order attributes**: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true
- **Confirm required items**:
  - Birthday card (c) - birthday=true
  - Decorative ribbon (e) - gift_wrap=true
  - Coaster (y) - gift_wrap=true
  - Extra cushioning pad (f) - courier=true
  - Cookies (b) - first_order=true
  - Tea (a) - first_order=true
  - Brand sticker (x) - member=true
  - Tasting sample (d) - gift_wrap=true
- **Execute pack operations** for each required item (a, b, c, d, e, f, x, y)
- **Seal the box** after confirming exactly one unit of each required item

## Cautions
- Do not assume requirements based on item names; follow explicit attribute mappings
- Verify all required items are included before sealing
- Reserve one call for seal() - total 8 pack calls + 1 seal call = 9 calls used
- Ensure no extra copies or missing items in the final box

Current observations and environment feedback always override this skill.