# Gift Box Packing Decision Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, gift_wrap, first_order, courier) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Analyze order attributes to select required items from the shelf
2. Pack exactly one unit of each required item using `pack(item)` calls
3. Seal the box with `seal()` when all required items are included and no extras exist

## Retrieved Lessons
- **Always include**:
  - `f` (Extra cushioning pad) when `courier` is true
  - `x` (Brand sticker) when `member` or `first_order` is true
  - `y` (Coaster) when `member` or `first_order` is true
- **Conditional inclusions**:
  - `c` (Birthday card) when `birthday` is true
  - `d` (Tasting sample) when `gift_wrap` or `first_order` is true
  - `e` (Decorative ribbon) when `gift_wrap` or `first_order` is true
  - `a` (Tea) and `b` (Cookies) when `first_order` is true
- **Avoid**:
  - `e` when `gift_wrap` is false
  - `x` and `y` when `gift_wrap` is false

## Execution Checklist
- **Verify order attributes**: birthday=true, courier=true, first_order=true, gift_wrap=true
- **Required items**:
  - `a` (Tea) - first_order is true
  - `b` (Cookies) - first_order is true
  - `c` (Birthday card) - birthday is true
  - `d` (Tasting sample) - gift_wrap is true
  - `e` (Decorative ribbon) - gift_wrap is true
  - `f` (Extra cushioning pad) - courier is true
  - `x` (Brand sticker) - first_order is true
  - `y` (Coaster) - first_order is true
- **Packing sequence**:
  1. Call `pack(a)`
  2. Call `pack(b)`
  3. Call `pack(c)`
  4. Call `pack(d)`
  5. Call `pack(e)`
  6. Call `pack(f)`
  7. Call `pack(x)`
  8. Call `pack(y)`
- **Final step**: Call `seal()` when all required items are packed

## Cautions
- Ensure no items are added beyond the required list
- Verify courier delivery requires `f` (Extra cushioning pad)
- Confirm first_order status affects `a`, `b`, `x`, and `y` inclusions
- Avoid packing `e` (Ribbon) when gift_wrap is false
- Reserve one call for sealing (total 8 pack calls + 1 seal = 9 calls)

Current observations and environment feedback always override this skill.