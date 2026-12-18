# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, member, first_order) and seal the box when exactly one unit of each required item is present.

## Possible Strategies
1. Pack items a (Tea), b (Cookies), and d (Tasting sample) when first_order is true and member is true
2. Include item c (Birthday card) only when birthday is true
3. Exclude items e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), and y (Coaster) since gift_wrap and courier are false
4. Verify the box contains exactly one unit of each required item before sealing

## Retrieved Lessons
- **Birthday card (c)** is required when birthday is true (confirmed by R04 and R13)
- **Tea (a), Cookies (b), Tasting sample (d)** are required for first-time members (R20)
- **Gift wrap (e) and courier (f)** dependencies are inactive in this profile
- **Brand sticker (x) and Coaster (y)** are not required for this combination of attributes

## Execution Checklist
- [ ] Check current profile: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
- [ ] Pack item a (Tea) - required for first_order and member
- [ ] Pack item b (Cookies) - required for first_order and member
- [ ] Pack item c (Birthday card) - required for birthday
- [ ] Pack item d (Tasting sample) - required for first_order
- [ ] Confirm box contains exactly [a, b, c, d] with one unit each
- [ ] Call seal() when verification is complete

## Cautions
- Avoid adding extra items (like x or y) that aren't explicitly required
- Verify all required items are included before sealing
- This strategy assumes no additional dependencies beyond observed attributes
- Adjust if new attribute combinations are encountered

Current observations and environment feedback always override this skill.