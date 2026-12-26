# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack a gift box based on order attributes (birthday, member, courier) and seal it with exactly the required items.

## Possible Strategies
1. Use attribute-based rules from `conditional-item-inclusion` to determine required items
2. Pack each required item exactly once using `pack(item)` calls
3. Reserve final call to seal the box

## Retrieved Lessons
- **conditional-item-inclusion**: 
  - If `gift_wrap` is true, pack `e` (Decorative ribbon) and `x` (Brand sticker)
  - If `courier` is true, pack `f` (Extra cushioning pad)
  - If `birthday` is true, pack `c` (Birthday card)
  - If `member` is true, pack `b` (Cookies) and `a` (Tea)
  - If `first_order` is true, pack `b` (Cookies) and `d` (Tasting sample)
- **multi-select-gb11-r12**: 
  - If `first_order` is true, pack `a` (Tea)
  - Exclude `y` (Coaster) from the box
- **multi-select-gb11-r10**: 
  - Exclude `x` (Brand sticker) and `y` (Coaster) when `birthday` and `gift_wrap` are true

## Execution Checklist
1. **Identify required items**:
   - If `birthday` is true → pack `c` (Birthday card)
   - If `courier` is true → pack `f` (Extra cushioning pad)
   - If `member` is true → pack `b` (Cookies) and `a` (Tea)
   - If `gift_wrap` is false → exclude `e` (Decorative ribbon) and `x` (Brand sticker)
   - If `first_order` is false → do not pack `d` (Tasting sample)
2. **Pack items**:
   - Call `pack(c)` for Birthday card
   - Call `pack(f)` for Extra cushioning pad
   - Call `pack(b)` and `pack(a)` for Cookies and Tea
3. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly the required items (no extras, no omissions)

## Cautions
- Assume attribute conditions are mutually exclusive unless explicitly stated
- Verify item requirements against all applicable attributes
- Reserve final call for `seal()` to ensure no extra units are packed
- Exclude `y` (Coaster) from the box as it's never required
- Do not pack `e` (Decorative ribbon) or `x` (Brand sticker) when `gift_wrap` is false

Current observations and environment feedback always override this skill.