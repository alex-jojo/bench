# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, member, first_order) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Check order attributes: birthday=true, first_order=true, member=true, gift_wrap=false, courier=false
2. Apply packing rules based on resolved conditions:
   - Birthday card (c) required for birthday=true
   - Cookies (b) and Tea (a) required for first_order=true
   - Brand sticker (x) required for member=true
   - No gift wrapping items needed (gift_wrap=false)
   - No courier padding required (courier=false)
3. Pack one unit of each required item
4. Seal the box with exactly the required items

## Retrieved Lessons
- Birthday card (c) is required when birthday is true (confirmed across multiple historical records)
- Cookies (b) and Tea (a) are required for first_order=true (confirmed in multiple records)
- Brand sticker (x) is required for member=true (confirmed in historical records)
- Gift wrapping items (e, y) are only required when gift_wrap is true
- Courier padding (f) is only required for courier=true
- Tasting sample (d) has unresolved conditions but is not required here

## Execution Checklist
- Verify order attributes: birthday=true, first_order=true, member=true
- Check shelf items against resolved conditions:
  - Pack c (Birthday card) for birthday=true
  - Pack b (Cookies) and a (Tea) for first_order=true
  - Pack x (Brand sticker) for member=true
- Ensure no other items are packed (gift_wrap=false, courier=false)
- Reserve one call to seal the box
- Confirm box contains exactly [a, b, c, x] before sealing

## Cautions
- Do not include items for unresolved conditions (e.g., tasting sample d)
- Verify all items against explicit attribute conditions
- Avoid packing items not explicitly required by the policy
- Confirm no extra items are added before sealing

Current observations and environment feedback always override this skill.