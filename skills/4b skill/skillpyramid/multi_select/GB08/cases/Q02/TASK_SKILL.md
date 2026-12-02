# Gift Box Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs and seals a gift box according to order attributes, ensuring exactly one unit of each required item for birthday and first-order scenarios.

## Possible Strategies
1. Identify required items based on birthday and first_order attributes.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb08-r10**: Birthday-specific logic requires packing a (Tea), b (Cookies), and c (Birthday card) when birthday is true.
- **multi-select-gb08-r13**: Profile-25 logic includes a (Tea), b (Cookies), and f (Extra cushioning pad) for courier delivery, but courier is false here.
- **multi-select-gb08-r03**: First_order logic with courier false and member false requires a (Tea), b (Cookies), and c (Birthday card) for birthday and first_order.

## Execution Checklist
1. **Check attributes**: Birthday is true, first_order is true, courier is false, member is false, gift_wrap is false.
2. **Pack required items**:
   - **a (Tea)**: Required for birthday and first_order.
   - **b (Cookies)**: Required for birthday and first_order.
   - **c (Birthday card)**: Required for birthday.
3. **Avoid unnecessary items**:
   - Do not pack f (Extra cushioning pad) as courier is false.
   - Do not pack d (Tasting sample), e (Decorative ribbon), x (Brand sticker), or y (Coaster) unless explicitly required by other attributes.
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of a, b, and c with no other items.

## Cautions
- **Policy constraints**: Items are required based on at most two attributes. Ensure no items are packed beyond the defined requirements.
- **Courier status**: Since courier is false, items like f (Extra cushioning pad) are not required.
- **First_order logic**: First_order requires a and b, while birthday requires c.
- **Environment feedback**: Always override this skill with current observation and environment feedback.

Current observations and environment feedback always override this skill.