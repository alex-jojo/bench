# Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs items according to specific order attributes when their conditions are met.

## Possible Strategies
- Evaluate each shelf item against the order's attributes to determine required items.
- Pack exactly one unit of each required item.
- Seal the box when all required items are packed.

## Retrieved Lessons
- **attribute-driven-packing**: Evaluates attributes for item selection.
- **multi-select-gb06-r05**: Handles attribute interactions (e.g., first_order, courier, gift_wrap).
- **multi-select-gb06-r19**: Manages item inclusion criteria (e.g., birthday, member).

## Execution Checklist
1. **Check attributes**: 
   - `birthday` is true → pack `c` (Birthday card).
   - `courier` is true → pack `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster).
   - `first_order` is true → pack `a` (Tea), `b` (Cookies), `d` (Tasting sample).
   - `gift_wrap` is true → pack `e` (Decorative ribbon), `y` (Coaster), `f` (Extra cushioning pad).
   - `member` is true → pack `a` (Tea), `b` (Cookies), `f` (Extra cushioning pad), `x` (Brand sticker).

2. **Pack items**:
   - Call `pack(a)`, `pack(b)`, `pack(c)`, `pack(d)`, `pack(e)`, `pack(f)`, `pack(x)`, `pack(y)`.

3. **Seal the box**:
   - Call `seal()` only when the box contains exactly one unit of each required item and no others.

## Cautions
- Do not assume attributes directly correlate to items; verify each item against up to two attributes.
- Ensure no extra items are packed beyond those required by the attributes.
- If an item is required by multiple attributes, include it only once.
- Current observations and environment feedback always override this skill.