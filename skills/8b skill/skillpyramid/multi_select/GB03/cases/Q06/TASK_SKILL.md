# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes and seal the box when all required items are included.

## Possible Strategies
1. Check order attributes: `gift_wrap` (true), `member` (true), `birthday` (false), `first_order` (false), `courier` (false)
2. Apply conditional rules:
   - Pack **a (Tea)** and **b (Cookies)** when `gift_wrap` is true
   - Pack **e (Decorative ribbon)** when `gift_wrap` is true
   - Exclude **c (Birthday card)** when `birthday` is false
   - Exclude **d (Tasting sample)** when `first_order` is false
   - Exclude **f (Extra cushioning pad)** when `courier` is false
   - Exclude **x (Brand sticker)** and **y (Coaster)** as no conditions require them in this profile
3. Confirm exactly one unit of each required item is packed before sealing

## Retrieved Lessons
- **Gift Wrap Requirement**: Items a, b, and e are required when gift_wrap is true (confirmed by multiple trajectories)
- **Member Status**: Member status affects inclusion of a and b but is secondary to gift_wrap conditions
- **Birthday Card**: Only required when birthday is true (excluded here due to false value)
- **First Order Exclusion**: d is excluded as first_order is false
- **Courier Exclusion**: f is excluded as courier is false
- **Unresolved Items**: x and y have no confirmed inclusion rules in this profile

## Execution Checklist
- **Check Attributes**: Confirm `gift_wrap` is true, `birthday` is false, `first_order` is false, `courier` is false
- **Pack Items**: 
  - Use `pack("a")` for Tea (required with gift_wrap)
  - Use `pack("b")` for Cookies (required with gift_wrap)
  - Use `pack("e")` for Decorative ribbon (required with gift_wrap)
- **Verify Quantity**: Ensure exactly one unit of each required item is present
- **Seal Box**: Call `seal()` only when the box contains exactly the required items with no extras

## Cautions
- Do not include items not specified by the policy (e.g., x, y)
- Avoid packing duplicates beyond required quantities
- Verify all required items are included before sealing
- This policy assumes no additional conditions for x and y; their inclusion may require further testing

Current observations and environment feedback always override this skill.