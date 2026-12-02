# Pack and Seal Gift Box for Birthday, Member, and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack and seal a gift box according to the order attributes: birthday (true), member (true), and first_order (true). Ensure exactly one unit of each required shelf item is packed and sealed.

## Possible Strategies
1. **Identify Required Items**: Based on the attributes, determine which shelf items are required. 
   - Always required: `a` (Tea), `b` (Cookies)
   - Birthday-specific: `c` (Birthday card)
   - Member and first_order-specific: `x` (Brand sticker), `f` (Extra cushioning pad), `y` (Coaster)
2. **Pack Items**: Use the `pack(item)` tool to add one unit of each required item.
3. **Seal Box**: Call `seal()` only when the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb08-r10**: Pack `a` and `b` always, and `c` if birthday is true.
- **multi-select-gb08-r19**: Pack `a`, `b`, and `f` if courier is true, but since courier is false, use member and first_order logic.
- **multi-select-gb08-r03**: When courier is false and member/first_order are true, pack `x`, `f`, `a`, `y`, `b`.

## Execution Checklist
- **Check Attributes**: Confirm birthday, member, and first_order are true.
- **Pack Required Items**:
  - Call `pack("a")` (Tea)
  - Call `pack("b")` (Cookies)
  - Call `pack("c")` (Birthday card) if birthday is true.
  - Call `pack("x")` (Brand sticker) if member is true.
  - Call `pack("f")` (Extra cushioning pad) if member is true and first_order is true.
  - Call `pack("y")` (Coaster) if first_order is true.
- **Seal Box**: Call `seal()` only after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- Ensure no extra items (e.g., `d`, `e`, `x`, `y`) are packed unless explicitly required.
- Verify attribute values match the current order profile.
- Only call `seal()` when the box contains exactly one unit of each required item.
- Do not include items not explicitly required by the policy.