# Gift Packing Based on Customer Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs and seals a gift box according to order attributes, including gift_wrap and member status, ensuring exactly one unit of each required item.

## Possible Strategies
Evaluate each shelf item against the order's attributes (gift_wrap, member) to determine if it's required. Include items that match any of the two attributes, then seal the box with exactly one unit of each required item.

## Retrieved Lessons
- courier-delivery-gift-packing-pattern (attribute-driven selection)
- multi-select-gb08-r11 (attribute-based item inclusion)
- multi-select-gb08-r10 (courier logic adaptation)

## Execution Checklist
1. Check if gift_wrap is true (required items: e - Decorative ribbon)
2. Check if member is true (required items: x - Brand sticker)
3. Pack exactly one unit of each required item (e and x)
4. Seal the box only when it contains exactly one unit of each required item and no other items.

## Cautions
- Avoid overpacking items not required by the attributes.
- Ensure sealing occurs only when the box contains exactly one unit of each required item.
- Do not include items like a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), f (Extra cushioning pad), y (Coaster) unless explicitly required by other attributes.
- Current observations and environment feedback always override this skill.