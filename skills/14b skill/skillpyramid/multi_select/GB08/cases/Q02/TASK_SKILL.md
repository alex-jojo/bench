# Gift-Box Packing Policy for First-Order Birthday Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a gift box for first-time customers with a birthday occasion, following a fixed packing policy that considers order attributes.

## Possible Strategies
1. Identify required items based on observed attributes (first_order: true, birthday: true)
2. Pack each required item once
3. Seal the box when all required items are packed

## Retrieved Lessons
- **multi-select-gb08-r03**: Confirms `a` (Tea) and `b` (Cookies) are required when `first_order` is true, even if other attributes (like `gift_wrap`) are false.
- **multi-select-gb08-r09**: Indicates `c` (Birthday card) is included when `birthday` is true.
- **multi-select-gb08-r14**: Shows `d` (Tasting sample) is not required when `first_order` is true and `courier` is false.

## Execution Checklist
1. **Check order attributes**: Confirm `first_order` is true and `birthday` is true.
2. **Pack required items**:
   - `a` (Tea) - Required for first-time orders
   - `b` (Cookies) - Required for first-time orders
   - `c` (Birthday card) - Required for birthday occasions
3. **Exclude unneeded items**:
   - Do not pack `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), or `y` (Coaster) based on current attributes.
4. **Seal the box**:
   - Only when the box contains exactly one unit each of `a`, `b`, and `c` with no other items.

## Cautions
- Do not assume item requirements based on names alone (e.g., "Birthday card" does not automatically mean it's required).
- Courier-related cushioning (item `f`) is not needed here since `courier` is false.
- Verify all inclusions against policy rules rather than relying on intuitive assumptions about item names or attributes.

Current observations and environment feedback always override this skill.