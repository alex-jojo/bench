# Gift Box Attribute Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes (birthday, member, first_order, gift_wrap, courier) and fixed packing policy, then pack and seal the box with exactly one unit of each required item.

## Possible Strategies
Evaluate each shelf item against the current order attributes using attribute-based inclusion rules. Pack each required item exactly once and seal the box when all required items are included.

## Retrieved Lessons
- "attribute-based-item-inclusion-checks-and-sealing" provides atomic logic for attribute-driven item validation, including rules like:
  - Include `c` (Birthday card) if `birthday` is true
  - Include `e` (Decorative ribbon) if `gift_wrap` is true
  - Include `f` (Extra cushioning pad) if `courier` is true
  - Include `a` (Tea) and `b` (Cookies) if `first_order` is true
  - Include `d` (Tasting sample) if `first_order` and `courier` are both true
- "multi-select-gb12-r09" demonstrates profile-specific item inclusion patterns for courier=true and first_order=true scenarios.

## Execution Checklist
1. Check order attributes: birthday=true, member=true, first_order=true, gift_wrap=true, courier=true
2. Apply inclusion rules:
   - Include `c` (Birthday card) due to `birthday=true`
   - Include `e` (Decorative ribbon) due to `gift_wrap=true`
   - Include `f` (Extra cushioning pad) due to `courier=true`
   - Include `a` (Tea) and `b` (Cookies) due to `first_order=true`
   - Include `d` (Tasting sample) due to `first_order=true` and `courier=true`
3. Pack each required item using `pack(item)`
4. Ensure no unneeded items are included (e.g., `x`, `y`, etc.)
5. Call `seal()` only when all required items are present and no extras exist

## Cautions
- Do not assume item inclusion based solely on attribute name matches
- Strictly follow the fixed packing policy even if it contradicts intuitive expectations
- Account for interactions between multiple attributes for each item (e.g., `d` requires both `first_order` and `courier`)
- Ensure exactly one unit of each required item is packed, and no extra units are added

Current observations and environment feedback always override this skill.