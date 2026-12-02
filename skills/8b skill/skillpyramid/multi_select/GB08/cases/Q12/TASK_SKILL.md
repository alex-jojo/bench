# Conditional Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Evaluate order attributes (birthday, courier, first_order, gift_wrap)
2. Apply conditional rules to select required items:
   - **Birthday card (c)**: Required if `birthday` is true
   - **Tasting sample (d)**: Required if `courier` is true
   - **Extra cushioning pad (f)**: Required if `courier` is true
   - **Decorative ribbon (e)**: Required if `gift_wrap` is true
   - **Cookies (b)**: Required if `first_order` is true
3. Pack one unit of each required item
4. Seal the box with exactly the required items

## Retrieved Lessons
- **Attribute-based selection**: Items depend on up to two attributes (e.g., `courier` triggers d and f)
- **No extraneous items**: Unneeded items invalidate task success
- **Rule specificity**: Lower-level rules define exact item-attribute mappings

## Execution Checklist
- **Attribute Evaluation**: Confirm `birthday=true`, `courier=true`, `first_order=true`, `gift_wrap=true`
- **Item Selection**:
  - Pack `b` (Cookies) due to `first_order=true`
  - Pack `c` (Birthday card) due to `birthday=true`
  - Pack `d` (Tasting sample) due to `courier=true`
  - Pack `e` (Decorative ribbon) due to `gift_wrap=true`
  - Pack `f` (Extra cushioning pad) due to `courier=true`
- **Packing**: Call `pack(b)`, `pack(c)`, `pack(d)`, `pack(e)`, `pack(f)` in any order
- **Sealing**: Call `seal()` after confirming exactly these items are present

## Cautions
- Avoid packing items not explicitly required by attributes (e.g., `a`/`x`/`y`)
- Ensure no extra units are packed
- Verify sealing occurs only after proper item selection
- Account for potential attribute overlaps (e.g., `courier` triggering multiple items)
- Prioritize rules with clear evidence over untested possibilities

Current observations and environment feedback always override this skill.