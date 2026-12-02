# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items must be included in a gift box based on order attributes like `gift_wrap`, `member`, and `first_order`, then pack and seal the box with exactly one unit of each required item.

## Possible Strategies
1. **Analyze Order Attributes**: Check `gift_wrap`, `member`, `first_order`, `birthday`, and `courier` values.
2. **Apply Conditional Rules**:
   - If `member` is true: Include **a (Tea)** and **b (Cookies)**.
   - If `gift_wrap` is true: Include **e (Decorative ribbon)**.
   - If `first_order` is true: Include **d (Tasting sample)**.
   - If `birthday` is true: Include **c (Birthday card)**.
   - If `courier` is true: Include **f (Extra cushioning pad)**.
3. **Pack Items**: Use `pack(item)` for each required item exactly once.
4. **Seal Box**: Call `seal()` only when the box contains exactly the required items with no extras.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Items are included based on attribute combinations (e.g., `member` → **a**, **b`; `gift_wrap` → **e**).
- **multi-select-gb12-r05**: Confirms **a**, **b** are required for `member` = true, and **e** is included for `gift_wrap` = true.
- **multi-select-gb12-r15**: Reinforces that **e** is included when `gift_wrap` is true, and other items like **c**, **d**, **f** are excluded unless explicitly required.

## Execution Checklist
- **Check Order Attributes**: Confirm `gift_wrap` = true, `member` = true, `first_order` = false, `birthday` = false, `courier` = false.
- **Pack Required Items**:
  - Call `pack("a")` for **Tea** (required by `member` = true).
  - Call `pack("b")` for **Cookies** (required by `member` = true).
  - Call `pack("e")` for **Decorative ribbon** (required by `gift_wrap` = true).
- **Verify Box Contents**: Ensure the box contains only **a**, **b**, and **e** with no duplicates or missing items.
- **Seal Box**: Call `seal()` only after confirming the box meets the above criteria.

## Cautions
- **Avoid Extra Items**: Do not include **c**, **d**, **f**, **x**, or **y** unless explicitly required by other attributes (e.g., `birthday` = true for **c**).
- **No Overpacking**: Each item must be packed exactly once. Multiple calls for the same item will add units but are unnecessary.
- **Profile-Specific Rules**: This skill assumes standard rules for `member` and `gift_wrap`. Adjustments may be needed for profiles with unique requirements (e.g., `courier` = true).
- **Seal Only Once**: Call `seal()` only after all required items are packed and verified. Premature sealing may result in an incorrect box.

Current observations and environment feedback always override this skill.