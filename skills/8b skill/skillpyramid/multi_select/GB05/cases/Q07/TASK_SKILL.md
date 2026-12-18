# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to pack based on order attributes like birthday, gift_wrap, member, and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Evaluate order attributes: birthday (true), gift_wrap (true), member (true), first_order (false), courier (false).
2. Identify required shelf items based on attribute combinations:
   - **c (Birthday card)**: Required if `birthday` is true.
   - **d (Tasting sample)**: Required if `member` is true.
   - **e (Decorative ribbon)**: Required if `courier` is true (but `courier` is false here).
   - **a (Tea)**: Required if `courier` or `first_order` is true (both false).
   - **b (Cookies)**: Required if `first_order` is true (false).
3. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **conditional-item-packing-based-on-order-attributes**: Items are tied to at most two attributes, and inclusion depends on attribute truth values.
- **multi-select-gb05-r02**: Items `c` (Birthday card) and `d` (Tasting sample) are required when `birthday` and `member` are true, respectively.
- **multi-select-gb05-r18**: Gift wrapping (`gift_wrap` = true) may require additional items, but no explicit rules are defined here.

## Execution Checklist
- **Check order attributes**: Confirm `birthday` = true, `gift_wrap` = true, `member` = true.
- **Pack required items**:
  - Call `pack("c")` for the Birthday card (required due to `birthday` = true).
  - Call `pack("d")` for the Tasting sample (required due to `member` = true).
- **Reserve one call for sealing**: After packing required items, call `seal()` to finalize the box.

## Cautions
- **Avoid assumptions**: Do not include items not explicitly tied to attributes (e.g., `e` or `a` are not required here).
- **Verify exact requirements**: Ensure no extras or omissions in the final box.
- **Seal only when ready**: Call `seal()` only after confirming all required items are packed exactly once.