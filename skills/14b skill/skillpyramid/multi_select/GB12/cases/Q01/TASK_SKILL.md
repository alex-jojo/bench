# Attribute-Based Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (birthday, member, first_order, gift_wrap, courier) and seal it according to strict validation rules.

## Possible Strategies
Evaluate each shelf item against the five order attributes using attribute-based inclusion checks. Pack exactly one unit of each eligible item, verify no extras are included, then seal the box when requirements are satisfied.

## Retrieved Lessons
- **multi-select-gb12-r09**: Attribute-based inclusion checks for gift box packing (e.g., include `f` only if `courier=true`)
- **attribute-based-item-inclusion-checks-and-sealing**: Strict validation of item eligibility (e.g., no assumptions about item requirements from names alone)
- **multi-select-gb12-r05**: Profile-specific item inclusion logic (e.g., `a` and `b` only if `first_order=true`)

## Execution Checklist
1. Evaluate each shelf item against the current order attributes:
   - Include `c` (Birthday card) only if `birthday=true`
   - Include `e` (Decorative ribbon) only if `gift_wrap=true`
   - Include `f` (Extra cushioning pad) only if `courier=true`
   - Include `a` (Tea) and `b` (Cookies) only if `first_order=true`
   - Include `d` (Tasting sample) only if `first_order=true` AND `courier=true`
   - All other items (`x`, `y`, etc.) are never required
2. Pack one unit of each eligible item using `pack(item)`
3. Ensure no unneeded items are included in the box
4. Seal the box only when all required items are present and no extras exist using `seal()`

## Cautions
- Cannot assume item requirements from names alone (e.g., "Birthday card" is not automatically included)
- Must strictly follow attribute-based rules even if they contradict expectations
- Requires explicit reference material for exact inclusion criteria
- No active flags in current profile may imply default/no requirements

Current observations and environment feedback always override this skill.