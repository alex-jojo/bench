# Gift Box Packing Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required shelf items for gift wrapping based on order attributes (birthday, gift_wrap, first_order, member, courier) and pack them exactly once, then seal the box.

## Possible Strategies
1. **Base Gift Wrap Items**: When `gift_wrap` is true, pack `a` (Tea), `b` (Cookies), and `e` (Decorative ribbon) as core requirements.
2. **Birthday Condition**: When `birthday` is true, add `c` (Birthday card).
3. **First Order Condition**: When `first_order` is true, confirm `a` (Tea) and `b` (Cookies) are included (already covered by base items).
4. **Courier Condition**: When `courier` is true, add `f` (Extra cushioning pad).
5. **Sealing**: Only seal when the box contains exactly the required items with no extras or omissions.

## Retrieved Lessons
- **Core Gift Wrap Items**: Always include `a`, `b`, and `e` when `gift_wrap` is true (from `gift-wrap-base-items`).
- **Birthday Card**: Required when `birthday` is true (from `gift-wrap-required-items`).
- **Courier Cushioning**: Required when `courier` is true (from `multi-select-gb04-r02`).
- **Avoid Overpacking**: Ensure no duplicates or unneeded items (from historical task_success criteria).

## Execution Checklist
- **Check `gift_wrap`**: If true, pack `a`, `b`, `e`.
- **Check `birthday`**: If true, pack `c`.
- **Check `courier`**: If true, pack `f`.
- **Verify Quantities**: Ensure exactly one unit of each required item.
- **Seal Box**: Call `seal()` only after confirming the box contains the correct items.

## Cautions
- **Attribute Conflicts**: Avoid adding items unnecessarily (e.g., `a` and `b` are already included in base items).
- **Courier Dependency**: `f` is required only when `courier` is true, even if `gift_wrap` is also true.
- **Task Success**: Ensure no extra items are packed; historical data shows task_success depends on exact item counts.

Current observations and environment feedback always override this skill.