# Gift Box Packing for First-Order Birthday Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for first-time customers (first_order: true) with birthday occasion (birthday: true) using conditional rules that include specific items based on order attributes.

## Possible Strategies
1. Use conditional-first-order-items to include Tea (a), Cookies (b), and Tasting Sample (d) when first_order: true
2. Add Birthday card (c) when birthday: true
3. Seal the box only after all required items are included

## Retrieved Lessons
- **conditional-first-order-items**: Confirms Tea (a), Cookies (b), and Tasting Sample (d) are required when first_order: true
- **multi-select-gb06-r13**: Indicates Birthday card (c) should be included when birthday: true

## Execution Checklist
1. Verify first_order: true in order attributes
2. Pack one unit each of a (Tea), b (Cookies), and d (Tasting sample) using pack() operations
3. Check if birthday: true in order attributes
4. If birthday: true, pack one unit of c (Birthday card)
5. Ensure no other items are included unless explicitly required by order attributes
6. Seal the box using seal() when all required items are present and no extraneous items exist

## Cautions
- Do not assume item inclusion based solely on item names; verify against explicit attribute rules
- Birthday-specific items require explicit policy confirmation beyond name matching
- Only apply these rules to orders with first_order: true and birthday: true attributes

Current observations and environment feedback always override this skill.