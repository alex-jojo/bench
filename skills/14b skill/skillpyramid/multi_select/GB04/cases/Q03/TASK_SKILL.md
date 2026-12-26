# Gift Box Policy Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift-box packing policy enforcement for orders with birthday=true, first_order=true, and member=true attributes

## Possible Strategies
Evaluate each shelf item against the fixed packing policy using the current profile attributes (birthday, first_order, member) to determine inclusion in the box. Pack required items exactly once and seal when requirements are satisfied.

## Retrieved Lessons
- From multi-select-gb04-r10: Items a (Tea) and b (Cookies) are required when first_order is true. Item d (Tasting sample) is not required when first_order is true.
- From multi-select-gb04-r14: Item c (Birthday card) is required when birthday is true.
- From multi-select-gb04-r02: Item c (Birthday card) should be excluded when birthday is false, but included when true.

## Execution Checklist
1. Evaluate item a (Tea): Required when first_order is true (current profile: true)
2. Evaluate item b (Cookies): Required when first_order is true (current profile: true)
3. Evaluate item c (Birthday card): Required when birthday is true (current profile: true)
4. Evaluate item e (Decorative ribbon): Required when gift_wrap is true (current profile: false)
5. Exclude items d, f, x, y as they are not required under current profile attributes
6. Pack one unit each of a, b, and c
7. Seal the box only when exactly three items (a, b, c) are present with no duplicates

## Cautions
- Do not assume item requirements based on item names (e.g., "Birthday card" is only required when birthday=true)
- Verify each item against the policy using the current profile attributes
- Ensure only one unit of each required item is packed
- Exclude items not explicitly required by the policy

Current observations and environment feedback always override this skill.