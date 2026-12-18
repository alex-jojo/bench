# Gift Box Packing Policy with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes, pack exactly one unit of each required item, and seal the box correctly.

## Possible Strategies
1. Evaluate order attributes: `first_order=true`, `courier=true`, `gift_wrap=false`
2. Apply conditional rules:
   - **a (Tea)**: Required for `first_order=true` (confirmed in R06, R12, R20)
   - **b (Cookies)**: Required for `first_order=true` (confirmed in R06, R12, R20)
   - **d (Tasting sample)**: Required for `first_order=true` (confirmed in R06, R12, R20)
   - **f (Extra cushioning pad)**: Required for `courier=true` (confirmed in R09, R12)
3. Avoid packing items not explicitly required (e.g., `c`, `e`, `x`, `y`)

## Retrieved Lessons
- **multi-select-gb03-r20**: Confirms `a`, `b`, `d` are required for `first_order=true` regardless of `member`
- **multi-select-gb03-r12**: Confirms `f` is required for `courier=true`
- **multi-select-gb03-r09**: Demonstrates `e` is not required when `gift_wrap=false`

## Execution Checklist
- **Check order attributes**: Confirm `first_order=true`, `courier=true`, `gift_wrap=false`
- **Pack items**:
  - Call `pack("a")` for Tea (required by first_order)
  - Call `pack("b")` for Cookies (required by first_order)
  - Call `pack("d")` for Tasting sample (required by first_order)
  - Call `pack("f")` for Extra cushioning pad (required by courier)
- **Seal box**: Call `seal()` only after confirming exactly these four items with no extras

## Cautions
- Do not include `c` (Birthday card) or `e` (Decorative ribbon) when `gift_wrap=false`
- Avoid adding `x` (Brand sticker) or `y` (Coaster) unless explicitly required
- Reserve one call to seal the box after confirming all required items
- Do not pack items beyond the four identified by the current profile