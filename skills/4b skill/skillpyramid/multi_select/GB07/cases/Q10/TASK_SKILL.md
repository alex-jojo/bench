# Pack Gift Items Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs required items for a gift box according to order attributes: member, courier, gift_wrap, birthday. Ensures exactly one unit of each required item based on attribute evaluations.

## Possible Strategies
1. Identify required items based on order attributes (birthday, member, courier). 
2. Pack one unit of each required item using the fixed attribute-driven policy.
3. Seal the box when all required items are packed.

## Retrieved Lessons
- When member is true, pack items a (Tea) and b (Cookies).
- When courier is true, pack items d (Tasting sample) and f (Extra cushioning pad).
- When birthday is true, pack item c (Birthday card).
- When member and courier are both true, pack item x (Brand sticker).
- When gift_wrap is true, pack items e (Decorative ribbon) and y (Coaster).

## Execution Checklist
- Check that member is true → pack a and b.
- Check that courier is true → pack d and f.
- Check that birthday is true → pack c.
- Check that member and courier are both true → pack x.
- Check that gift_wrap is false → do not pack e and y.

## Cautions
- Ensure no extra items are packed. Only pack items required by the attributes.
- Check that the box is sealed only when all required items are present.
- If gift_wrap is false, do not include items e and y in the final box.
- Verify that the sealed box contains exactly one unit of each required item (a, b, d, f, c, x) and no other items.