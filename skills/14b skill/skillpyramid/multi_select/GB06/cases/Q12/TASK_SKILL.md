# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with known attributes (birthday, courier, first_order) using attribute-based conditional rules to determine required items.

## Possible Strategies
1. Use conditional-item-inclusion rules to determine required items based on order attributes
2. Pack exactly one unit of each required item
3. Seal the box only when all required items are included and no extraneous items are present

## Retrieved Lessons
- **multi-select-gb06-r08** establishes atomic rules: 
  - `c` (Birthday card) if `birthday` is true
  - `f` (Extra cushioning pad) if `courier` is true
  - `a` (Tea) and `b` (Cookies) if `first_order` is true
- **multi-select-gb06-r19** emphasizes sealing only after exact item inclusion verification
- **multi-select-gb06-r15** confirms reliance on conditional rules for item inclusion

## Execution Checklist
1. Confirm order attributes: birthday=true, courier=true, first_order=true
2. Apply conditional rules:
   - Pack `c` (Birthday card) for birthday=true
   - Pack `f` (Extra cushioning pad) for courier=true
   - Pack `a` (Tea) and `b` (Cookies) for first_order=true
3. Verify no unneeded items (e.g., `d`, `e`, `x`, `y`) are included
4. Ensure exactly one unit of each required item is present
5. Call `seal()` only when all required items are packed and no extraneous items exist

## Cautions
- Never include items not explicitly required by conditional rules (e.g., `d`, `x`, `y`)
- Courier delivery (true) requires `f` (cushioning) but not `e` (ribbon) unless gift_wrap is true
- First_order (true) triggers `a` and `b` but does not require `d` (tasting sample)
- Always validate that sealing occurs only after all required items are present

Current observations and environment feedback always override this skill.