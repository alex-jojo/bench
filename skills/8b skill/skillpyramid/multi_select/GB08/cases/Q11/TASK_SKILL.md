# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping based on order attributes (gift_wrap, member, courier), pack exactly one unit of each, then seal the box.

## Possible Strategies
1. Analyze order attributes (gift_wrap=true, member=true, courier=true)
2. Determine required shelf items based on attribute combinations:
   - **a (Tea)**: Always required (confirmed in multiple trajectories)
   - **e (Decorative ribbon)**: Required when `gift_wrap` is true (direct rule)
   - **d (Tasting sample)** and **f (Extra cushioning pad)**: Required when `courier` is true (confirmed in R04)
   - **x (Brand sticker)**: Required when `member` is true (confirmed in R10)
3. Pack one unit of each required item
4. Seal the box with exactly the required items

## Retrieved Lessons
- **a (Tea)** is always required (R10, R04, R20)
- **e (Decorative ribbon)** is required for `gift_wrap=true` (R10)
- **d (Tasting sample)** and **f (Extra cushioning pad)** are required for `courier=true` (R04)
- **x (Brand sticker)** is required for `member=true` (R10)
- Avoid packing items not explicitly required (e.g., b, c, y) to prevent extras

## Execution Checklist
- **Check attributes**: `gift_wrap=true`, `member=true`, `courier=true`
- **Pack items**:
  - `pack(a)` (Tea) - Always required
  - `pack(e)` (Decorative ribbon) - Required for gift_wrap=true
  - `pack(d)` (Tasting sample) - Required for courier=true
  - `pack(f)` (Extra cushioning pad) - Required for courier=true
  - `pack(x)` (Brand sticker) - Required for member=true
- **Seal** the box when the box contains exactly these items (no extras)

## Cautions
- Do not include items not explicitly required (e.g., b, c, y) to avoid task failure
- Verify that no extra items are packed
- Reserve one call to seal the box
- Current observations and environment feedback always override this skill