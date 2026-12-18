# Gift Box Packing Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes like birthday, first-time purchase, and gift wrapping.

## Possible Strategies
1. Check the order attributes: birthday is true, first_order is true, gift_wrap is false, courier is false, and member is false.
2. Apply the packing rules to identify required items:
   - **Always include**:
     - `x` (Brand sticker) and `y` (Coaster) because `first_order` is true.
   - **Conditional inclusions**:
     - `c` (Birthday card) because `birthday` is true.
     - `d` (Tasting sample) and `e` (Decorative ribbon) because `first_order` is true.
     - `a` (Tea) and `b` (Cookies) because `first_order` is true.
   - **Avoid**:
     - `f` (Extra cushioning pad) is not required since `courier` is false.
3. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **Always include** `x` and `y` when `first_order` is true.
- **Birthday card** (`c`) is required when `birthday` is true.
- **Tasting sample** (`d`) and **Decorative ribbon** (`e`) are required when `first_order` is true.
- **Tea** (`a`) and **Cookies** (`b`) are required when `first_order` is true.
- **Extra cushioning pad** (`f`) is only required if `courier` is true, which it is not in this case.

## Execution Checklist
- **Check order attributes**: Confirm `birthday`, `first_order`, `gift_wrap`, `courier`, and `member` values.
- **Pack required items**:
  - `a` (Tea)
  - `b` (Cookies)
  - `c` (Birthday card)
  - `d` (Tasting sample)
  - `e` (Decorative ribbon)
  - `x` (Brand sticker)
  - `y` (Coaster)
- **Seal the box** after packing all required items.

## Cautions
- Ensure no extra or unnecessary items are packed.
- Verify that all required items are included based on the order attributes.
- Do not include `f` (Extra cushioning pad) since `courier` is false.
Current observations and environment feedback always override this skill.