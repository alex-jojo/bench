# Pack Gift Items Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs required items for a gift box according to order attributes: courier, gift_wrap, and first_order. Ensures exactly one unit of each required item based on attribute evaluations.

## Possible Strategies
1. Evaluate courier delivery (true) → pack tasting sample (d) and extra cushioning pad (f).
2. Evaluate gift_wrap (true) → pack decorative ribbon (e) and coaster (y).
3. Check birthday (false) → no birthday card (c) required.
4. Check member (false) → no tea (a) or cookies (b) required.
5. Check first_order (true) → no additional items required beyond courier and gift_wrap.

## Retrieved Lessons
- Courier delivery requires tasting sample (d) and extra cushioning pad (f).
- Gift wrapping requires decorative ribbon (e) and coaster (y).
- Birthday occasion (false) and member status (false) do not add required items.
- First_order does not trigger additional items beyond courier and gift_wrap.

## Execution Checklist
- [ ] Pack tasting sample (d) if courier is true.
- [ ] Pack extra cushioning pad (f) if courier is true.
- [ ] Pack decorative ribbon (e) if gift_wrap is true.
- [ ] Pack coaster (y) if gift_wrap is true.
- [ ] Do not pack birthday card (c), tea (a), or cookies (b) as they are not required.
- [ ] Reserve one call to seal the box after packing all required items.

## Cautions
- Only pack items explicitly required by the attributes (courier, gift_wrap).
- Do not add unneeded items like birthday card (c) or brand sticker (x).
- Sealing is only allowed when the box contains exactly one unit of each required item.
- First_order does not influence item selection in this scenario.