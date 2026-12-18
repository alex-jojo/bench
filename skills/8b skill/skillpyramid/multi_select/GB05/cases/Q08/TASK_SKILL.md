# Conditional Gift Box Packing for Birthday, First Order, and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs exactly one unit of each required shelf item based on the order attributes: birthday, first_order, and gift_wrap. Ensures the box contains no unneeded items before sealing.

## Possible Strategies
1. **Evaluate Order Attributes**: Confirm `birthday` is true, `first_order` is true, and `gift_wrap` is true.
2. **Determine Required Items**:
   - **Birthday card (c)**: Required when `birthday` is true.
   - **Cookies (b)**: Required when `first_order` is true.
   - **Tea (a)**: Required when `first_order` is true (as `courier` is false).
   - **Decorative ribbon (e)**: Required for gift wrapping, even if not tied to other attributes.
3. **Pack Items**: Use `pack(item)` for each required item.
4. **Seal Box**: Call `seal()` only when the box contains exactly the required items with no extras.

## Retrieved Lessons
- **conditional-item-packing-based-on-order-attributes**: Items are tied to at most two attributes. Confirm inclusion based on `birthday`, `first_order`, and `gift_wrap`.
- **multi-select-gb05-r02**: For Profile-23, `c`, `b`, and `a` are required when `birthday` and `first_order` are true. `e` may be included for gift wrapping.
- **multi-select-gb05-r18**: Gift wrap requires conditional item selection, including `e` if unconditionally required.

## Execution Checklist
- **Confirm Attributes**: Ensure `birthday`, `first_order`, and `gift_wrap` are true.
- **Pack Items**:
  - Call `pack("c")` for the Birthday card.
  - Call `pack("b")` for Cookies.
  - Call `pack("a")` for Tea.
  - Call `pack("e")` for Decorative ribbon (if gift_wrap requires it).
- **Seal Box**: After packing all required items, call `seal()`.

## Cautions
- **Attribute Conflicts**: Ensure no item is included unless explicitly tied to the evaluated attributes.
- **Gift Wrap Uncertainty**: `e` may be required for gift wrapping even if not tied to other attributes. Verify based on historical patterns.
- **No Extras**: Avoid packing items not explicitly required by the attributes to prevent incorrect final boxes.

Current observations and environment feedback always override this skill.