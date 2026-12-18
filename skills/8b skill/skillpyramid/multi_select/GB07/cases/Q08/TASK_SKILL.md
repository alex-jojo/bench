# Gift Box Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box by evaluating order attributes and applying conditional rules to include/exclude items.

## Possible Strategies
1. **Evaluate Attributes**: Check the values of `birthday`, `member`, `gift_wrap`, `courier`, and `first_order`.
2. **Apply Conditional Rules**:
   - Include `a` (Tea) if `member` or `first_order` is true.
   - Include `b` (Cookies) if `member` or `first_order` is true.
   - Include `c` (Birthday card) if `birthday` is true.
   - Include `d` (Tasting sample) if `courier` is true.
   - Always include `f` (Extra cushioning pad).
   - Include `e` (Decorative ribbon) if `gift_wrap` is true.
   - Exclude `y` (Coaster) unless explicitly required.

## Retrieved Lessons
- **Conditional Item Inclusion Policy**: 
  - `f` (Extra cushioning pad) is always required for courier deliveries.
  - `e` (Decorative ribbon) is required for gift wrapping.
  - `a` and `b` are required for first-time orders.
- **First-Order Courier Deliveries**:
  - Confirmed inclusion of `a`, `b`, and `f` when `first_order` and `courier` are true.
- **Gift Wrap Orders**:
  - `e` is required when `gift_wrap` is true.
  - `d` is not required in this profile.

## Execution Checklist
1. **Check Order Attributes**: Confirm `courier`, `first_order`, and `gift_wrap` are true.
2. **Pack Required Items**:
   - Call `pack("a")` for Tea (first_order = true)
   - Call `pack("b")` for Cookies (first_order = true)
   - Call `pack("e")` for Decorative ribbon (gift_wrap = true)
   - Call `pack("f")` for Extra cushioning pad (courier = true)
3. **Verify Box Contents**: Ensure exactly one unit of each required item (a, b, e, f) and no others.
4. **Seal Box**: Call `seal()` only when the box contains exactly the required items.

## Cautions
- Do not include `y` (Coaster) unless explicitly required by an attribute rule.
- Always include `f` (Extra cushioning pad) for courier deliveries.
- Verify that no extra items are added; the box must contain exactly the required items.
- Reserve one call to seal the box after all required items are packed.

Current observations and environment feedback always override this skill.