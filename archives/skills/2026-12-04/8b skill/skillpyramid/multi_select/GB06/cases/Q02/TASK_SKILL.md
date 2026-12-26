# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes (birthday, first_order), pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. **Identify required items** using attribute-based rules from historical records.
2. **Pack one unit** of each required item using `pack(item)` tool.
3. **Seal the box** with `seal()` when all required items are included exactly once.

## Retrieved Lessons
- **Item c (Birthday card):** Required if `birthday` is true (confirmed by R19 and R10).
- **Item b (Cookies):** Required if `first_order` is true (confirmed by R08).
- **Item e (Decorative ribbon):** Required if `gift_wrap` is true (delegated to gift-wrap-decorative-ribbon skill).
- **Items a, f, x, y:** Not required in this profile due to `member` false and `gift_wrap` false.

## Execution Checklist
1. **Check order attributes:** Confirm `birthday` is true and `first_order` is true.
2. **Pack required items:**
   - Use `pack("b")` for Cookies (required by first_order).
   - Use `pack("c")` for Birthday card (required by birthday).
3. **Verify box contents:** Ensure no extra items are packed.
4. **Seal the box:** Call `seal()` after confirming exact item counts.

## Cautions
- Avoid packing items not specified in attribute-based rules (e.g., a, e, f, x, y).
- Ensure no duplicates or omissions in the final box.
- Adjust if environment feedback contradicts expected item requirements.