# Gift Box Packing for Profile-09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to a fixed policy for a customer profile with all attributes (birthday, courier, first_order, gift_wrap, member) set to true.

## Possible Strategies
Evaluate each shelf item against the packing policy using the customer's attributes to determine required items, then pack each once and seal.

## Retrieved Lessons
- **multi-select-gb04-r08**: Include birthday card (c) when `birthday` is true.
- **multi-select-gb04-r11**: Exclude items not explicitly required by attributes.
- **multi-select-gb04-r15**: Pack items based on conditional attributes: `first_order` → a (Tea) and d (Tasting sample); `member` → b (Cookies); `gift_wrap` → e (Decorative ribbon); `courier` → f (Extra cushioning pad).

## Execution Checklist
1. **Check attributes**: Confirm all five attributes (birthday, courier, first_order, gift_wrap, member) are true.
2. **Pack required items**:
   - **a (Tea)**: Required due to `first_order` being true.
   - **b (Cookies)**: Required due to `member` being true.
   - **c (Birthday card)**: Required due to `birthday` being true.
   - **d (Tasting sample)**: Required due to `first_order` being true.
   - **e (Decorative ribbon)**: Required due to `gift_wrap` being true.
   - **f (Extra cushioning pad)**: Required due to `courier` being true.
3. **Exclude other items**: Do not pack x (Brand sticker), y (Coaster), or any other items not explicitly required by the attributes.
4. **Seal the box**: Only when all required items (a, b, c, d, e, f) are included exactly once, with no extraneous items.

## Cautions
- Strictly follow the packing policy to avoid incorrect item inclusion or omission.
- Do not assume additional requirements for items not explicitly tied to the customer's attributes.
- Ensure the box contains exactly one unit of each required item and no others.

Current observations and environment feedback always override this skill.