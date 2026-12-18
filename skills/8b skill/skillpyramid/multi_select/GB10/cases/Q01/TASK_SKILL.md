# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for gift boxing based on order attributes and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Analyze order attributes to identify required items
2. Pack one unit of each required item using `pack(item)`
3. Seal the box with `seal()` when exactly the required items are present

## Retrieved Lessons
- **Core Gift Wrap Items**: When `gift_wrap` is true, pack `a (Tea)`, `b (Cookies)`, and `f (Extra cushioning pad)` (from `pack-a-b-f-for-gift-wrap`).
- **Birthday Card**: Required only when `birthday` is true (from `multi-select-gb10-r17`).
- **First-Order Members**: When `first_order` and `member` are true, pack `a`, `b`, and `d` (from `multi-select-gb10-r15`).
- **Default Case**: When no attributes are true, no items are required (inferred from absence of conditions in retrieved skills).

## Execution Checklist
- **Check order attributes**: All attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`) are false.
- **Determine required items**: No attributes are true, so no items are required.
- **Pack items**: No items to pack.
- **Seal the box**: Call `seal()` when the box is empty.

## Cautions
- Assumes no items are required when all attributes are false.
- If additional items are observed in the future, update the policy accordingly.
- No evidence supports including `x` (Brand sticker) or `y` (Coaster) in this scenario.

Current observations and environment feedback always override this skill.