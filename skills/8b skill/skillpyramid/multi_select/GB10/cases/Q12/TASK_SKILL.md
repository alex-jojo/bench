# Gift Box Packing for First-Order Courier Shipment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order customer with courier delivery and no gift wrap, then seal the box.

## Possible Strategies
1. **Confirm required items** based on `first_order=true` and `courier=true` attributes.
2. **Pack** the identified items using `pack(item)` for each required shelf ID.
3. **Seal** the box only after verifying exactly the required items are present.

## Retrieved Lessons
- **multi-select-gb10-r19**: Confirms `a` (Tea) and `b` (Cookies) are always required. `f` (Extra cushioning pad) is required when `courier` is true.
- **pack-a-b-f-for-gift-wrap**: Provides a baseline for packing `a`, `b`, and `f` when `gift_wrap` is true, but this skill adapts it to `gift_wrap=false` by focusing on `courier` and `first_order`.

## Execution Checklist
- **Check `first_order` and `courier` attributes**: Ensure both are true.
- **Pack `a` (Tea)**: Required for all first-order shipments.
- **Pack `b` (Cookies)**: Required for all first-order shipments.
- **Pack `f` (Extra cushioning pad)**: Required for courier deliveries.
- **Avoid packing** `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `x` (Brand sticker), or `y` (Coaster) unless explicitly required by other attributes.
- **Call `seal()`** only after confirming the box contains exactly `a`, `b`, and `f` with no extras.

## Cautions
- **Do not assume** `member` status affects item requirements unless explicitly stated.
- **Avoid including** items like `d` or `e` unless `gift_wrap` is true, which it is not in this case.
- **Reserve one call** to seal the box after all required items are packed.

Current observations and environment feedback always override this skill.