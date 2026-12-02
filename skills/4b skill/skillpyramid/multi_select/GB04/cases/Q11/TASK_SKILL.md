# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with exactly one unit of each required shelf item based on order attributes (member, gift_wrap, courier) and seal it when complete.

## Possible Strategies
1. Identify required items using order attributes:
   - `member` → include x (Brand sticker)
   - `courier` → include d (Tasting sample), f (Extra cushioning pad)
   - `gift_wrap` → include e (Decorative ribbon)
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **member** → x (Brand sticker) is required.
- **courier** → d (Tasting sample), f (Extra cushioning pad) are required.
- **gift_wrap** → e (Decorative ribbon) is required.
- Items are required based on up to two attributes.
- Sealing is only allowed when the box meets exact requirements.

## Execution Checklist
1. Check order attributes: member is true, courier is true, gift_wrap is true.
2. Pack x (Brand sticker) using `pack(x)`.
3. Pack d (Tasting sample) using `pack(d)`.
4. Pack f (Extra cushioning pad) using `pack(f)`.
5. Pack e (Decorative ribbon) using `pack(e)`.
6. Confirm box contains exactly one unit of x, d, f, e.
7. Seal the box using `seal()`.

## Cautions
- Only pack items explicitly required by attributes (member, courier, gift_wrap).
- Do not add extra items or skip required ones.
- Sealing is only allowed when the box meets exact requirements.
- Environment feedback may override assumptions about item requirements.