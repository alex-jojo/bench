# Gift Box Packing for Birthday, Member, and Courier Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to pack based on the order attributes: birthday, member, and courier.

## Possible Strategies
1. Pack **c** (Birthday card) when `birthday` is true.
2. Pack **a** (Tea) and **b** (Cookies) when `member` is true.
3. Pack **f** (Extra cushioning pad) when `courier` is true.
4. Seal the box only after confirming exactly one unit of each required item.

## Retrieved Lessons
- **Birthday Requirement**: When `birthday` is true, include `c` (Birthday card) as confirmed by historical records.
- **Member Requirement**: When `member` is true, include `a` (Tea) and `b` (Cookies) as per conditional-item-inclusion rules.
- **Courier Requirement**: When `courier` is true, include `f` (Extra cushioning pad) as specified in multi-select-gb02-r05.
- **Exclusion Rules**: Avoid packing `e` (Decorative ribbon), `x` (Brand sticker), `y` (Coaster), or `d` (Tasting sample) unless explicitly required by active attributes.

## Execution Checklist
- **Pack `c`** (Birthday card) for `birthday` = true.
- **Pack `a`** (Tea) for `member` = true.
- **Pack `b`** (Cookies) for `member` = true.
- **Pack `f`** (Extra cushioning pad) for `courier` = true.
- **Seal** the box only after confirming the box contains exactly `a`, `b`, `c`, and `f` with no extras.

## Cautions
- Ensure no unneeded items (e.g., `e`, `x`, `y`) are included, as they did not earn rewards in historical records.
- Verify the box contains exactly one unit of each required item before sealing.
- Do not add items beyond those specified by the active attributes.