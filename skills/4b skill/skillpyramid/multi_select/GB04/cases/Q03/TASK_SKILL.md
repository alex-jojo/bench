# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that abstracts the common logic of determining which items to pack based on order attributes, ensuring the box contains exactly the required items for the given order profile.

## Possible Strategies
Evaluate each shelf item against order attributes (birthday, member, first_order) to determine inclusion. Pack exactly one unit of each required item, then seal the box.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Abstract logic for attribute-driven packing.
- **multi-select-gb04-r18**: Specific rules for first_order and birthday conditions.
- **multi-select-gb04-r15**: First_order and gift_wrap interactions.

## Execution Checklist
1. **Check order attributes**: birthday=true, first_order=true, member=true, gift_wrap=false, courier=false.
2. **Pack required items**:
   - **c (Birthday card)**: Required for `birthday=true`.
   - **a (Tea)**: Required for `first_order=true`.
   - **b (Cookies)**: Required for `first_order=true`.
   - **d (Tasting sample)**: Required for `first_order=true`.
   - **x (Brand sticker)**: Required for `member=true`.
3. **Seal the box** after confirming exactly one unit of each required item and no extras.

## Cautions
- Overlapping attribute requirements may necessitate prioritization.
- Ensure no extra items are added beyond required ones.
- Current observations and environment feedback always override this skill.