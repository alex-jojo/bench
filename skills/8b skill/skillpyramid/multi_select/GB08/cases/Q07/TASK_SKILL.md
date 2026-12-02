# Gift Box Packing for Courier & Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required item for an order with `courier: true` and `gift_wrap: true`, then seal the box.

## Possible Strategies
1. **Identify Required Items**: 
   - `d` (Tasting sample) required when `courier` is true (from multi-select-gb08-r04).
   - `f` (Extra cushioning pad) required when `courier` is true (from multi-select-gb08-r04).
   - `e` (Decorative ribbon) required when `gift_wrap` is true (from multi-select-gb08-r04).
2. **Pack Items**: Add one unit of each required item using `pack(item)` calls.
3. **Seal Box**: Call `seal()` after confirming the box contains only the required items.

## Retrieved Lessons
- **Attribute Dependencies**: Items `d`, `f`, and `e` are explicitly tied to `courier` and `gift_wrap` attributes (from multi-select-gb08-r04 and multi-select-gb08-r20).
- **No Extraneous Items**: Avoid adding items not explicitly required by the attributes (from gift-box-packing-policy-based-on-order-attributes).
- **Sealing Condition**: Seal only when the box contains exactly the required items (from conditional-gift-box-packing-framework).

## Execution Checklist
- **Check Order Attributes**: Confirm `courier: true` and `gift_wrap: true`.
- **Pack Required Items**: 
  - Call `pack("d")` for Tasting sample (courier required).
  - Call `pack("f")` for Extra cushioning pad (courier required).
  - Call `pack("e")` for Decorative ribbon (gift_wrap required).
- **Verify Box Contents**: Ensure no additional items are present.
- **Seal Box**: Call `seal()` after packing all required items.

## Cautions
- **Attribute Overlaps**: Ensure no item is packed based on untested attribute combinations (e.g., `courier` and `gift_wrap` together).
- **Unlisted Items**: Avoid including items not explicitly tied to the current attributes (e.g., `c`, `x`, `y` are not required here).
- **Call Limits**: Reserve one call for sealing; use remaining calls for packing.

Current observations and environment feedback always override this skill.