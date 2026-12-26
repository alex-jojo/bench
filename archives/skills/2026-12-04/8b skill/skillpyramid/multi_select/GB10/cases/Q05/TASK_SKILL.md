# Gift Box Packing Rules Based on Order Attributes

## Purpose
Determines which items to pack based on order attributes using conditional logic from the shared skill. Packs exactly one unit of each required item and seals the box.

## Possible Strategies
1. Evaluate order attributes: birthday=true, gift_wrap=true, member=true
2. Apply conditional rules from `conditional-item-inclusion`:
   - Birthday (true) → include item `c` (Birthday card)
   - Gift wrap (true) → include items `a` (Tea), `b` (Cookies), `e` (Ribbon), `f` (Cushioning pad)
   - Member (true) → include item `x` (Brand sticker)
3. Pack exactly one unit of each required item
4. Seal the box when all required items are included

## Retrieved Lessons
- From `conditional-item-inclusion`: 
  - Birthday → `c`
  - Gift wrap → `a`, `b`, `e`, `f`
  - Member → `x`
- From `multi-select-gb10-r18`: 
  - Member status directly influences inclusion of `x`
- From `multi-select-gb10-r15`: 
  - Gift wrap inclusion overrides exclusion rules for `e`, `x`, `y`

## Execution Checklist
- Confirm order attributes: birthday=true, gift_wrap=true, member=true
- Pack items in any order:
  - `pack("a")`
  - `pack("b")`
  - `pack("c")`
  - `pack("e")`
  - `pack("f")`
  - `pack("x")`
- After all items are packed, call `seal()` when box contains exactly: `[a, b, c, e, f, x]`

## Cautions
- Ensure no extra items are added beyond the required list
- Verify all required items are present before sealing
- This configuration assumes no overlapping condition conflicts (e.g., `courier` not affecting this profile)
- Sealing is only allowed when box contains exactly the required items

Current observations and environment feedback always override this skill.