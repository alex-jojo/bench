# Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, first_order, member) and seal the box according to the store's fixed packing policy.

## Possible Strategies
1. Identify required items using the order attributes:
   - Birthday (true): Include birthday card (c)
   - First order (true): Include brand sticker (x) and extra cushioning pad (f)
   - Member (true): Include brand sticker (x)
2. Ensure no extra items are packed beyond required ones.
3. Use `pack()` for each required item and `seal()` once all required items are packed.

## Retrieved Lessons
- Items are required based on up to two attributes (e.g., birthday + first_order).
- First_order and member status often correlate with branded or cushioning items.
- Birthday card is always required for birthday occasions.

## Execution Checklist
- Check order attributes: birthday (true), first_order (true), member (true)
- Pack birthday card (c) for birthday occasion
- Pack brand sticker (x) for member status
- Pack extra cushioning pad (f) for first_order and member
- Pack decorative ribbon (e) for first_order and birthday
- Ensure box contains exactly one unit of each required item
- Call `seal()` when box is complete

## Cautions
- Do not pack items not required by any attribute (e.g., tea, cookies, tasting sample, coaster).
- Avoid extra packs of required items (e.g., only one unit of each required item).
- Confirm box is empty before sealing.
- Current observations and environment feedback always override this skill.