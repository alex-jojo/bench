# Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a high-level framework for determining which gift items to pack based on order attributes and enforcing correct sealing procedures.

## Possible Strategies
1. Evaluate each shelf item against order attributes to determine required items.
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **"gift-packing-policy-based-on-order-attributes"**: Defines the core policy for evaluating items based on attributes.
- **"multi-select-gb01-r09"**: Specifies that first_order and member status determine inclusion of tea and cookies.
- **"multi-select-gb01-r13"**: Indicates that member status alone can require brand stickers.

## Execution Checklist
1. **Check order attributes**: first_order is true, member is true, birthday is false, gift_wrap is false, courier is false.
2. **Determine required items**:
   - **a (Tea)**: Required due to member status.
   - **b (Cookies)**: Required due to first_order status.
   - **x (Brand sticker)**: Required due to member status.
3. **Pack items**: Call `pack("a")`, `pack("b")`, and `pack("x")`.
4. **Seal box**: Call `seal()` only after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- Avoid adding extra items not required by attributes.
- Ensure sealing occurs only after all required items are packed once.
- Verify that no items are omitted based on attribute conditions.
- Current observations and environment feedback always override this skill.