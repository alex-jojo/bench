# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes (birthday, first_order, member), pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Evaluate shelf items against order attributes using conditional rules from retrieved skills.
2. Pack required items based on attribute combinations.
3. Seal the box only after confirming exactly one unit of each required item is included.

## Retrieved Lessons
- **Item 'a' (Tea)**: Required if `member` or `first_order` is true (from multi-select-gb04-r17).
- **Item 'b' (Cookies)**: Required if `member` or `first_order` is true (from multi-select-gb04-r17).
- **Item 'c' (Birthday card)**: Required if `birthday` is true (from conditional-item-inclusion-based-on-attributes).
- **Item 'd' (Tasting sample)**: Required if `first_order` is true (from multi-select-gb04-r17).
- **Item 'x' (Brand sticker)**: Required if `member` and `first_order` are both true (from multi-select-gb04-r10).

## Execution Checklist
- **Check order attributes**: birthday=true, first_order=true, member=true, gift_wrap=false, courier=false.
- **Pack 'a' (Tea)**: Required due to `member` and `first_order` being true.
- **Pack 'b' (Cookies)**: Required due to `member` and `first_order` being true.
- **Pack 'c' (Birthday card)**: Required due to `birthday` being true.
- **Pack 'd' (Tasting sample)**: Required due to `first_order` being true.
- **Pack 'x' (Brand sticker)**: Required due to `member` and `first_order` being true.
- **Avoid packing 'e' (Decorative ribbon)**: `gift_wrap` is false.
- **Avoid packing 'f' (Extra cushioning pad)**: `courier` is false.
- **Avoid packing 'y' (Coaster)**: No applicable attribute conditions.
- **Seal the box**: Only after confirming exactly one unit of each required item is included and no extras are present.

## Cautions
- Ensure no extra items are packed; verify attribute combinations.
- Reserve the final call for sealing to avoid premature closure.
- This skill applies only to the observed profile (`gift_wrap` = false, `courier` = false). Other profiles require further analysis.