# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes and pack exactly one unit of each required shelf item for gift boxes with conditional inclusion rules.

## Possible Strategies
1. Evaluate order attributes (member, gift_wrap, courier, birthday, first_order)
2. Identify required shelf items based on attribute combinations:
   - **a (Tea)** and **b (Cookies)** when `member` is true
   - **e (Decorative ribbon)** when `gift_wrap` is true
   - **f (Extra cushioning pad)** when `courier` is true
3. Pack exactly one unit of each required item
4. Seal the box with no extraneous items

## Retrieved Lessons
- **Conditional inclusion rules** from "conditional-item-inclusion-based-on-order-attributes" apply:
  - `member` → a, b
  - `gift_wrap` → e
  - `courier` → f
- **Profile-specific rules** from "multi-select-gb12-r15" add:
  - `courier` requires f
  - `gift_wrap` excludes e (conflict resolved by prioritizing explicit attribute rules)
- **Member benefits** from "multi-select-gb12-r05" confirm a, b are required for members

## Execution Checklist
1. **Verify attributes**: Confirm `member` (true), `gift_wrap` (true), `courier` (true)
2. **Pack required items**:
   - Call `pack("a")` for Tea (member benefit)
   - Call `pack("b")` for Cookies (member benefit)
   - Call `pack("e")` for Decorative ribbon (gift_wrap)
   - Call `pack("f")` for Extra cushioning pad (courier)
3. **Seal the box**:
   - Call `seal()` when box contains exactly [a, b, e, f] with no extras

## Cautions
- Avoid adding items not explicitly required by attributes (e.g., c, d, x, y)
- Ensure exactly one unit of each required item
- Courier requires f even if other conditions vary
- Member status guarantees a and b inclusion
- Gift_wrap requires e despite profile-specific exclusions

Current observations and environment feedback always override this skill.