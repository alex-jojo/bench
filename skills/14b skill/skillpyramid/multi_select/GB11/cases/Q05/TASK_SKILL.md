# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional gift-box packing based on order attributes like `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`

## Possible Strategies
Evaluate each shelf item against order attributes to determine inclusion, pack required items once, and seal when complete

## Retrieved Lessons
- conditional-item-inclusion-based-on-order-attributes: Provides framework for evaluating item inclusion based on order attributes
- multi-select-gb11-r20: Suggests profile-based item selection logic
- multi-select-gb11-r09: Indicates need for exact quantity control

## Execution Checklist
1. **Evaluate Order Attributes**: Confirm `gift_wrap` is true (current order has `gift_wrap: true`)
2. **Apply Conditional Rules**: 
   - Include `e` (Decorative ribbon) when `gift_wrap` is true (confirmed in multiple trajectories)
   - Exclude `x` (Brand sticker) when `member` is false (current order has `member: false`)
   - No evidence of other items being required for this profile
3. **Pack Items**: Use `pack("e")` to add one unit of Decorative ribbon
4. **Seal Box**: Call `seal()` only when exactly one unit of required item is present (no other items)

## Cautions
- Do not assume item requirements based on name matches; verify through attribute evaluation
- Ensure sealing only occurs after all required items are packed
- Respect the fixed packing policy even if it contradicts intuitive expectations

Current observations and environment feedback always override this skill.