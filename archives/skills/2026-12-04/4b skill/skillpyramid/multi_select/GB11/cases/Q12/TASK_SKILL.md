# Attribute-Based Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing to select and pack exactly one unit of each required shelf item based on order attributes, then seal the box.

## Possible Strategies
1. Evaluate order attributes: birthday, gift_wrap, first_order, courier.
2. Pack items required by at least one attribute, ensuring no duplicates.
3. Seal the box only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **attribute-driven-gift-packing-pattern**: Required items depend on attribute combinations (e.g., gift_wrap → e, x; first_order → a, b, d; birthday → c; courier → f).
- **multi-select-gb11-r14**: Gift_wrap true requires a, b, d, e; birthday true requires c.
- **multi-select-gb11-r12**: Courier true requires f; gift_wrap true requires e, x.

## Execution Checklist
1. **Check attributes**: birthday = true, courier = true, first_order = true, gift_wrap = true.
2. **Identify required items**:
   - **a (Tea)**: Required by first_order and gift_wrap.
   - **b (Cookies)**: Required by first_order and gift_wrap.
   - **c (Birthday card)**: Required by birthday.
   - **d (Tasting sample)**: Required by first_order and gift_wrap.
   - **e (Decorative ribbon)**: Required by gift_wrap.
   - **f (Extra cushioning pad)**: Required by courier.
   - **x (Brand sticker)**: Required by gift_wrap.
3. **Pack each required item once**:
   - Call `pack("a")`
   - Call `pack("b")`
   - Call `pack("c")`
   - Call `pack("d")`
   - Call `pack("e")`
   - Call `pack("f")`
   - Call `pack("x")`
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item and no extras.

## Cautions
- Ensure items are required by at most two attributes to avoid overpacking.
- Verify attributes match the current order profile (e.g., courier = true requires f).
- No item removal once packed; sealing must occur exactly when all required items are present.
- Current observations and environment feedback always override this skill.