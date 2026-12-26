# Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (member, first_order, birthday, gift_wrap, courier) and enforce correct sealing procedures.

## Possible Strategies
1. Evaluate each shelf item against order attributes to determine if it is required.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-packing-policy-based-on-order-attributes**: Defines the core policy for evaluating item requirements based on attributes.
- **multi-select-gb01-r09**: Confirms that items like `a` (Tea) and `b` (Cookies) are required when `member` is true.
- **multi-select-gb01-r10**: Validates that `e` (Decorative ribbon) is required when `gift_wrap` is true.

## Execution Checklist
1. **Check order attributes**: 
   - `member` is true, `gift_wrap` is true, `first_order` is false, `birthday` is false, `courier` is false.
2. **Determine required items**:
   - `a` (Tea) and `b` (Cookies) are required because `member` is true.
   - `e` (Decorative ribbon) is required because `gift_wrap` is true.
3. **Pack required items**:
   - Call `pack(a)`, `pack(b)`, and `pack(e)`.
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item (a, b, e) and no others.

## Cautions
- Ensure no extra items are packed (e.g., `c`, `d`, `f`, `x`, `y` are not required in this profile).
- Verify that all required items are included before sealing.
- Do not seal the box until the box contains exactly one unit of each required item.
- If the box contains extra items or missing items, the sealing will fail.