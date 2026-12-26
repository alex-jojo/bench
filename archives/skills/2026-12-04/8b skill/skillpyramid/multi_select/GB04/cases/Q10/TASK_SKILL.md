# Gift Box Packing with Conditional Items

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes (birthday, member, courier) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Evaluate each shelf item against order attributes using conditional logic from retrieved skills.
2. Pack required items based on the following rules:
   - **a (Tea)**: Required if `member` is true.
   - **b (Cookies)**: Required if `member` or `first_order` is true.
   - **c (Birthday card)**: Required if `birthday` is true.
   - **d (Tasting sample)**: Required if `courier` is true (overrides `gift_wrap` condition).
   - **f (Extra cushioning pad)**: Required if `courier` is true.
   - **y (Coaster)**: Required if `courier` is true.
3. Reserve the final call to seal() when all required items are included.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-attributes**: Use attribute-driven inclusion logic for items a, b, c, d, f, y.
- **multi-select-gb04-r11**: Include courier-specific items d (Tasting sample) and y (Coaster) when `courier` is true.
- **multi-select-gb04-r09**: Include birthday card (c) when `birthday` is true.

## Execution Checklist
- **Check order attributes**: birthday=true, member=true, courier=true, gift_wrap=false, first_order=false.
- **Pack required items**:
  - Call `pack("a")` (Tea) since `member` is true.
  - Call `pack("b")` (Cookies) since `member` is true.
  - Call `pack("c")` (Birthday card) since `birthday` is true.
  - Call `pack("d")` (Tasting sample) since `courier` is true (overrides `gift_wrap` condition).
  - Call `pack("f")` (Extra cushioning pad) since `courier` is true.
  - Call `pack("y")` (Coaster) since `courier` is true.
- **Seal the box**: Call `seal()` after confirming the box contains exactly the required items (a, b, c, d, f, y) and no others.

## Cautions
- Ensure no extra items are added; verify attribute-based inclusion rules.
- Reserve at least one call for sealing.
- If `gift_wrap` is false, items dependent on it (e.g., d, e) are included only if overridden by courier-specific rules.
Current observations and environment feedback always override this skill.