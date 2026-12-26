# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for this order and seal the box based on the customer's order attributes (birthday, courier, first_order).

## Possible Strategies
1. **Evaluate Order Attributes**: Check the values of `birthday`, `courier`, and `first_order`.
2. **Pack Items Based on Conditions**:
   - **a (Tea)**: Required if `first_order` is true.
   - **b (Cookies)**: Required if `first_order` is true.
   - **c (Birthday card)**: Required if `birthday` is true.
   - **d (Tasting sample)**: Required if `courier` is true.
   - **e (Decorative ribbon)**: Required if `courier` is true (as per specific profile rules).
   - **f (Extra cushioning pad)**: Required if `courier` is true.
3. **Seal the Box**: Only seal when the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Attribute-driven-gift-packing**: Maps items to attributes (e.g., `first_order` → `a`, `b`; `courier` → `d`, `f`).
- **multi-select-gb06-r16**: Explicitly requires `e` and `f` if `courier` is true.
- **gift-packing-based-on-order-attributes**: General rules for item inclusion based on attributes.

## Execution Checklist
1. **Check Order Attributes**: Confirm `birthday: true`, `courier: true`, `first_order: true`.
2. **Pack Required Items**:
   - Call `pack("a")` (Tea) for `first_order`.
   - Call `pack("b")` (Cookies) for `first_order`.
   - Call `pack("c")` (Birthday card) for `birthday`.
   - Call `pack("d")` (Tasting sample) for `courier`.
   - Call `pack("e")` (Decorative ribbon) for `courier` (specific rule).
   - Call `pack("f")` (Extra cushioning pad) for `courier`.
3. **Seal the Box**: Call `seal()` only after confirming the box contains exactly one unit of each required item (`a`, `b`, `c`, `d`, `e`, `f`).

## Cautions
- **Avoid Over-Packing**: Ensure no extra items (e.g., `x`, `y`) are included.
- **Attribute Conflicts**: Resolve conflicts between general and specific rules (e.g., `e` required by `courier` vs. `gift_wrap`).
- **Profile-Specific Rules**: Follow specific skills like `multi-select-gb06-r16` when applicable.
- **Sealing Timing**: Reserve the final call for sealing only after verifying the box meets criteria.

Current observations and environment feedback always override this skill.