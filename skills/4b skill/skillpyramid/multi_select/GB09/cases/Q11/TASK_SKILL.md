# Gift Box Packing Policy for Courier, Member, and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with courier delivery, gift wrap, and member status. The sealed box must contain only the required items.

## Possible Strategies
1. Confirm the order attributes: courier is true, gift_wrap is true, member is true.
2. Use the policy to determine required items based on the attributes.
3. Pack exactly one unit of each required item.
4. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-box-packing-policy**: Determines required items based on order attributes.
- **multi-select-gb09-r11**: Requires items based on courier, gift_wrap, and member status.

## Execution Checklist
1. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
2. **Pack** `f` (Extra cushioning pad) if `courier` is true.
3. **Pack** `x` (Brand sticker) if `member` is true.
4. **Pack** `y` (Coaster) if `gift_wrap` is true.
5. **Seal** the box after confirming exactly one unit of each required item and no others.

## Cautions
- Assumes policy aligns with courier, member, and gift_wrap attributes.
- Overrides any conflicting item-specific rules.
- Ensure no extra items are packed; sealing is restricted to the exact packing state.
- Current observations and environment feedback always override this skill.