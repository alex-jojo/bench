# Pack and Seal Gift Box Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, courier, member) and seal the box. The policy ensures each item is required by at most two attributes.

## Possible Strategies
1. **Evaluate attributes**: Check the current order attributes (birthday, courier, member) to determine required items.
2. **Pack required items**: Use the `pack(item)` function to add one unit of each required item.
3. **Seal the box**: Call `seal()` only when the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Attribute-driven selection**: Items are required based on combinations of attributes (e.g., birthday + courier).
- **Profile-based inclusion**: Member status requires specific items (a, b, d, x) when true.
- **Courier dependency**: Courier delivery requires f (Extra cushioning pad) and may require e (Decorative ribbon) if gift_wrap is true.

## Execution Checklist
1. **Check attributes**: 
   - Birthday is true → require c (Birthday card) if gift_wrap is true.
   - Courier is true → require f (Extra cushioning pad).
   - Member is true → require a (Tea), b (Cookies), d (Tasting sample), x (Brand sticker).
2. **Pack items**:
   - a (Tea): Required by birthday and courier.
   - b (Cookies): Required by birthday and courier.
   - d (Tasting sample): Required by member.
   - x (Brand sticker): Required by member.
   - f (Extra cushioning pad): Required by courier.
3. **Seal the box**:
   - Confirm the box contains exactly one unit of each required item (a, b, d, x, f).
   - No other items should be present.

## Cautions
- **Overpacking**: Ensure no item is required by more than two attributes.
- **Attribute conflicts**: If an item is required by multiple attributes, prioritize based on policy constraints.
- **Courier dependency**: Courier delivery may require additional items like e (Decorative ribbon) if gift_wrap is true, but this is unconfirmed in this profile.
- **Member status**: Member requirements (a, b, d, x) are valid even if first_order is false.