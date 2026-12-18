# Gift Box Conditional Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes (gift_wrap, member, courier) and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. **Evaluate Attributes**: Check `gift_wrap`, `member`, `courier`, `birthday`, and `first_order` values
2. **Apply Conditional Rules**:
   - Include `a` (Tea) if `member` or `first_order` is true
   - Include `b` (Cookies) if `member` or `first_order` is true
   - Include `c` (Birthday card) if `birthday` is true
   - Include `d` (Tasting sample) if `courier` is true
   - Always include `f` (Extra cushioning pad)
   - Include `e` (Decorative ribbon) if `gift_wrap` is true
   - Exclude `y` (Coaster) unless explicitly required
3. **Pack Items**: Use `pack(item)` for each required item
4. **Seal Box**: Call `seal()` only when the box contains exactly the required items

## Retrieved Lessons
- From `conditional-item-inclusion-policy`: Member status influences tea and cookies inclusion
- From `multi-select-gb07-r10`: Gift wrap requires decorative ribbon
- From `multi-select-gb07-r18`: Courier requires extra cushioning pad
- From `multi-select-gb07-r03`: Member status triggers tea and cookies inclusion

## Execution Checklist
- **Check Attributes**: Confirm `gift_wrap=true`, `member=true`, `courier=true`
- **Pack Items**:
  - `a` (Tea) - Member is true
  - `b` (Cookies) - Member is true
  - `f` (Extra cushioning pad) - Courier is true
  - `e` (Decorative ribbon) - Gift wrap is true
- **Verify Count**: Ensure exactly one unit of each required item
- **Seal Box**: Call `seal()` when box contains [a, b, e, f]

## Cautions
- Do not include `c` (Birthday card) since `birthday=false`
- Exclude `d` (Tasting sample) and `y` (Coaster) as no rules require them
- Always include `f` (Extra cushioning pad) regardless of other attributes
- Reserve one call to seal the box after packing all required items
- Verify the box contains no unneeded items before sealing

Current observations and environment feedback always override this skill.