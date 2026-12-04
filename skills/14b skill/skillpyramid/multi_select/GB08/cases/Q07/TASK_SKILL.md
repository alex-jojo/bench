# Gift Box Packing for Courier and Gift Wrap Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift-box packing for orders with courier delivery and gift wrapping, ensuring exactly one unit of required items.

## Possible Strategies
Determine required items based on order attributes (courier, gift_wrap), pack each once, and seal the box.

## Retrieved Lessons
- **multi-select-gb08-r10**: Confirmed that `e` (Decorative ribbon) is required when `gift_wrap` is true, and `f` (Extra cushioning pad) is required when `courier` is true. These items were rewarded in successful steps.
- **multi-select-gb08-r16**: Confirmed that `e` (Decorative ribbon) is required when `gift_wrap` is true, and `c` (Birthday card) is required when `birthday` is true. However, in this case, `birthday` is false, so `c` is excluded.
- **multi-select-gb08-r11**: Highlighted the importance of including only required items (e.g., `e` for gift wrap) and avoiding unneeded items (e.g., `f` was incorrectly packed in some cases, leading to failure).

## Execution Checklist
1. **Check order attributes**: Confirm `courier` is true and `gift_wrap` is true.
2. **Pack required items**:
   - Use `pack(e)` for `e` (Decorative ribbon) because `gift_wrap` is true.
   - Use `pack(f)` for `f` (Extra cushioning pad) because `courier` is true.
3. **Avoid unneeded items**: Do not pack `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `x` (Brand sticker), or `y` (Coaster) because they are not required under the current order attributes.
4. **Seal the box**: Call `seal()` only when the box contains exactly one unit of `e` and `f` with no other items.

## Cautions
- Must verify item requirements against current order attributes (e.g., `birthday`, `first_order`, `member`).
- Avoid adding unnecessary items like `a` or `b` unless explicitly required by the profile.
- Ensure proper sealing after all required items are packed and no extras are included.

Current observations and environment feedback always override this skill.