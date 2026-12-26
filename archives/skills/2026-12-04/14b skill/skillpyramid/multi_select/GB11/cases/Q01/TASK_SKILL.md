# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes and seal the box with exactly one unit of each required item.

## Possible Strategies
Evaluate each shelf item against the order's attributes using the store's fixed packing policy. Pack items based on attribute combinations that trigger their inclusion, and seal the box when all required items are packed with no extras.

## Retrieved Lessons
- **multi-select-gb11-r19** indicates that items like `b` (Cookies) and `e` (Ribbon) may be required for `first_order=true` or `gift_wrap=true`, but these attributes are false here.
- **multi-select-gb11-r01** shows that items like `a` (Tea), `b` (Cookies), `d` (Sample), and `f` (Cushioning) are required when `courier=true`, but this attribute is false here.
- **multi-select-gb11-r04** confirms that `c` (Birthday card) is excluded when `birthday=false`, which aligns with the current order profile.
- **multi-select-gb11-r07** suggests that items like `a`, `b`, and `f` are tied to `courier=true`, which is not the case here.

## Execution Checklist
1. Confirm that all order attributes (birthday, member, first_order, gift_wrap, courier) are false.
2. Evaluate each shelf item against the packing policy:
   - No items are required when all attributes are false (as no conditions are met).
3. Pack no items since none are required by the current order profile.
4. Seal the box when the box is empty (no items packed) and no calls remain unused.

## Cautions
- No items are required when all attributes are false, so sealing an empty box is correct.
- Avoid packing any items not explicitly required by the policy or order attributes.
- Ensure the box is sealed only after confirming no required items are missing and no unneeded items are present.

Current observations and environment feedback always override this skill.