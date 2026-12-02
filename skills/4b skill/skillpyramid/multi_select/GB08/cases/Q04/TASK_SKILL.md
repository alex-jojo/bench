# Gift Box Packing for Birthday with Member Status

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs a gift box for a birthday order with a store member, ensuring exactly one unit of required items based on profile attributes (birthday and member status).

## Possible Strategies
Evaluate shelf items against birthday and member attributes to determine required items. Pack one unit of each required item and seal the box when all required items are included.

## Retrieved Lessons
- **multi-select-gb08-r10**: Birthday and member logic requires packing the Birthday card (c) when birthday is true.
- **multi-select-gb08-r19**: Conditional packing for profile attributes (birthday and member) includes essential items like Tea (a) and Cookies (b) when applicable.
- **multi-select-gb08-r13**: Reusable courier logic adaptation, but adjusted for non-courier scenarios to focus on birthday and member attributes.

## Execution Checklist
1. **Check attributes**: Confirm birthday is true and member is true.
2. **Identify required items**:
   - Pack **a** (Tea) and **b** (Cookies) as they are always required for birthday orders.
   - Pack **c** (Birthday card) explicitly for birthday.
   - Do not pack **d** (Tasting sample), **e** (Decorative ribbon), **f** (Extra cushioning pad), **x** (Brand sticker), or **y** (Coaster) unless explicitly required by other attributes (e.g., gift_wrap, courier).
3. **Pack items**:
   - Call `pack("a")` to add Tea.
   - Call `pack("b")` to add Cookies.
   - Call `pack("c")` to add Birthday card.
4. **Seal the box**:
   - Call `seal()` only when the box contains exactly one unit of each required item (a, b, c) and no other items.

## Cautions
- **Courier delivery logic**: This skill does not apply to courier delivery (courier is false in this case). Focus solely on birthday and member attributes.
- **Avoid extra items**: Ensure no unnecessary items (d, e, f, x, y) are added beyond required ones.
- **Sealing condition**: Seal only after confirming the box contains exactly one unit of each required item and no others. Do not seal prematurely or after adding extra items.

Current observations and environment feedback always override this skill.