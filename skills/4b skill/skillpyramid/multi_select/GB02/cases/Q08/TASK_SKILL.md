# Gift Box Packing for Birthday Occasion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday occasion and seal the box according to the fixed packing policy.

## Possible Strategies
1. Identify required items based on the "birthday" attribute being true.
2. Ensure exactly one unit of each required item is packed.
3. Seal the box only when all required items are present once and no extras are included.

## Retrieved Lessons
- **Gift Box Packing Policy**: Items are required based on order attributes. For birthday occasions, the "Birthday card" (c) is required.
- **Attribute-Based Requirements**: Items are required according to at most two of the five attributes. In this case, only "birthday" is true, so only c is required.
- **Sealing Conditions**: The box must contain exactly one unit of each required item with no extras.

## Execution Checklist
1. **Check Order Attributes**: Confirm "birthday" is true (it is).
2. **Identify Required Items**: Only "c" (Birthday card) is required.
3. **Pack Items**: Call `pack('c')` to add one unit of the required item.
4. **Verify Contents**: Ensure the box contains exactly one unit of "c" and no other items.
5. **Seal Box**: Call `seal()` only when the box meets the criteria.

## Cautions
- Do not assume items are required based on item names.
- Check all five attributes for item requirements.
- Avoid extra items or missing required items.
- The policy is fixed, so follow the exact conditions for each item.
- Current observations and environment feedback always override this skill.