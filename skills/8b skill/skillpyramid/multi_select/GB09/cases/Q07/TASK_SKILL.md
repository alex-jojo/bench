# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping based on order attributes, pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. **Identify required items** based on the following rules:
   - **c (Birthday card)**: Required if `birthday` is true.
   - **e (Decorative ribbon)**: Required if `gift_wrap` is true.
   - **a (Tea), b (Cookies), d (Tasting sample), x (Brand sticker), y (Coaster)**: Required if `first_order` is true.
   - **f (Extra cushioning pad)**: Required only if `courier` is true (not applicable here).
2. **Pack** items based on the above rules, ensuring exactly one unit of each required item.
3. **Seal** the box only when it contains exactly the required items and no extras.

## Retrieved Lessons
- **Birthday card (c)** is required when `birthday` is true (confirmed in R10, R11, and R16).
- **Decorative ribbon (e)** is required when `gift_wrap` is true (confirmed in R10, R11, and R16).
- **Tea (a), Cookies (b), Tasting sample (d), Brand sticker (x), Coaster (y)** are required when `first_order` is true (confirmed in R02, R11, and R16).
- **Extra cushioning pad (f)** is not required here since `courier` is false.

## Execution Checklist
1. **Check order attributes**: `birthday` = true, `first_order` = true, `gift_wrap` = true, `courier` = false.
2. **Pack required items**:
   - Call `pack("c")` for the Birthday card.
   - Call `pack("e")` for the Decorative ribbon.
   - Call `pack("a")`, `pack("b")`, `pack("d")`, `pack("x")`, and `pack("y")` for first_order requirements.
3. **Verify box contents**: Ensure exactly one unit of each required item (c, e, a, b, d, x, y) and no extras.
4. **Seal the box** using `seal()` when all required items are packed.

## Cautions
- **Avoid adding extra items** even if space remains.
- **Do not include items** not explicitly tied to the current attributes (e.g., f is excluded due to `courier` = false).
- **Verify all required items** are included before sealing to avoid incorrect final boxes.
- **Reserve one call** to finish with `seal()`.

Current observations and environment feedback always override this skill.