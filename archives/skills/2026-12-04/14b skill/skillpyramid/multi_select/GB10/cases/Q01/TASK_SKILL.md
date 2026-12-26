# Gift Box Policy Verification for No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify and execute gift box packing policy when no order attributes (birthday, member, first_order, gift_wrap, courier) are active, ensuring only required items are packed and the box is sealed correctly.

## Possible Strategies
Evaluate shelf items against packing policy rules using order attributes, pack required items once, and seal the box when all requirements are met. When no attributes are active, no items are required by the policy.

## Retrieved Lessons
- **multi-select-gb10-r18**: Atomic reuse for conditional packing of `c` (Birthday card) and `f` (Extra cushioning pad) based on `birthday` or `courier` attributes.
- **multi-select-gb10-r13**: Conditional item evaluation for `e` (Decorative ribbon) when `gift_wrap` is true and standard items like `a`, `b`, `d` under specific conditions.
- **multi-select-gb10-r06**: Profile-specific item delegation for `a` (Tea) and `b` (Cookies) when `gift_wrap` or `courier` are active.

## Execution Checklist
1. Confirm no order attributes are active (birthday, member, first_order, gift_wrap, courier are all false).
2. Evaluate each shelf item against the packing policy:
   - No items are required when all attributes are false.
3. Ensure the box remains empty (no items are packed).
4. Call `seal()` to finalize the empty box.

## Cautions
- Must avoid adding items not required by the policy (e.g., `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y` are not required when no attributes are active).
- Ensure the box is sealed only when it contains exactly one unit of every required item (in this case, zero items).
- Verify all packing decisions against the fixed store policy, which does not require items when no attributes are met.

Current observations and environment feedback always override this skill.