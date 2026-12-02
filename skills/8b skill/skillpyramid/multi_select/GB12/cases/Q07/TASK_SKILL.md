# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (gift_wrap, courier) and seal the box with no extra items.

## Possible Strategies
1. **Identify required items** using attribute-based rules:
   - `gift_wrap` = true → include **a (Tea)** and **b (Cookies)** (from conditional-item-inclusion-based-on-order-attributes)
   - `courier` = true → include **f (Extra cushioning pad)** (from multi-select-gb12-r15)
2. **Pack one unit** of each required item using `pack(item)` calls
3. **Seal the box** with `seal()` after confirming no extras

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Gift wrapping requires Tea (a) and Cookies (b). Courier requires Extra cushioning pad (f).
- **multi-select-gb12-r15**: Courier delivery mandates **f (Extra cushioning pad)**. Gift wrap mandates **a** and **b**.
- **Verification**: Ensure box contains only **a**, **b**, and **f** when `gift_wrap` and `courier` are true.

## Execution Checklist
- **Check attributes**: Confirm `gift_wrap` = true and `courier` = true
- **Pack items**:
  - Call `pack("a")` for Tea
  - Call `pack("b")` for Cookies
  - Call `pack("f")` for Extra cushioning pad
- **Seal box**: Call `seal()` only after confirming box contains exactly **a**, **b**, and **f** (no extras)

## Cautions
- **Do not include** items like **c**, **d**, **e**, **x**, or **y** unless explicitly required by other attributes
- **Reserve one call** for sealing; do not seal until all required items are packed
- **Verify counts**: Each required item must appear exactly once in the box
- **Avoid duplicates**: Do not pack the same item more than once

Current observations and environment feedback always override this skill.