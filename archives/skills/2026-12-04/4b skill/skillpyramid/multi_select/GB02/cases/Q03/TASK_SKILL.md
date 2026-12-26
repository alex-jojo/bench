# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that orchestrates gift packing by evaluating boolean order attributes (birthday, first_order, gift_wrap, courier, member) to determine required items and ensure proper sealing.

## Possible Strategies
1. **Evaluate attributes**: Check the current order attributes (birthday, first_order, member, gift_wrap, courier) to determine which shelf items are required.
2. **Pack required items**: Use the policy to pack exactly one unit of each required item based on attribute combinations.
3. **Seal the box**: Only seal when the box contains exactly one unit of every required item and no others.

## Retrieved Lessons
- **multi-select-gb02-r04**: Requires `a` (Tea) if `member` and `first_order` are true; requires `b` (Cookies) if `first_order` is true; requires `c` (Birthday card) if `birthday` is true.
- **multi-select-gb02-r02**: Requires `a` (Tea) if `birthday` is true; requires `b` (Cookies) if `first_order` is true; requires `c` (Birthday card) if `birthday` is true.
- **multi-select-gb02-r04**: Requires `c` (Birthday card) if `birthday` is true.

## Execution Checklist
1. **Check attributes**: 
   - `birthday` is true → pack `c` (Birthday card).
   - `first_order` is true → pack `b` (Cookies).
   - `member` is true → pack `a` (Tea).
2. **Pack items**: 
   - Call `pack("a")` to add Tea.
   - Call `pack("b")` to add Cookies.
   - Call `pack("c")` to add Birthday card.
3. **Verify box**: Ensure the box contains exactly `a`, `b`, and `c` (no duplicates or extra items).
4. **Seal box**: Call `seal()` only after confirming the box has exactly one unit of each required item.

## Cautions
- **Avoid extra items**: Do not pack `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), or `y` (Coaster) unless explicitly required by attributes (e.g., `gift_wrap` or `courier`).
- **Attribute dependencies**: If `gift_wrap` or `courier` were true, additional items might be required, but they are not applicable here.
- **Sealing timing**: Seal only after all required items are confirmed to be packed once. Premature sealing results in task failure.
- **Profile-specific rules**: This skill applies to the current profile (birthday=true, first_order=true, member=true, gift_wrap=false, courier=false). Adjustments may be needed for other profiles.