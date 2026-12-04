# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with specific attributes (birthday, first_order, gift_wrap) using conditional logic for standard and profile-specific items.

## Possible Strategies
1. Use conditional-gift-item-inclusion to handle standard gift items (c, e, f) based on birthday, gift_wrap, and courier attributes.
2. Apply profile-specific rules from retrieved skills for non-standard items (a, b, d, y) when first_order and gift_wrap are true.
3. Exclude items not explicitly required by attribute conditions (e.g., x when member is false, f when courier is false).

## Retrieved Lessons
- **conditional-gift-item-inclusion** determines inclusion of c (Birthday card) for birthday=true and e (Decorative ribbon) for gift_wrap=true.
- **multi-select-gb05-r01** specifies that a (Tea) and b (Cookies) are required when first_order and gift_wrap are true, and d (Tasting sample) is required for first_order=true. y (Coaster) is included for gift_wrap=true.
- **multi-select-gb05-r05** enforces exact unit requirements and excludes unneeded items like x (Brand sticker) when member=false.

## Execution Checklist
1. Check order attributes: birthday=true, first_order=true, gift_wrap=true, courier=false, member=false.
2. Pack **c (Birthday card)** via conditional-gift-item-inclusion (birthday=true).
3. Pack **e (Decorative ribbon)** via conditional-gift-item-inclusion (gift_wrap=true).
4. Pack **a (Tea)** and **b (Cookies)** per profile-specific rules for first_order and gift_wrap.
5. Pack **d (Tasting sample)** for first_order=true.
6. Pack **y (Coaster)** for gift_wrap=true.
7. Exclude **f (Extra cushioning pad)** (courier=false) and **x (Brand sticker)** (member=false).
8. Seal the box only when all required items (a, b, c, d, e, y) are present exactly once.

## Cautions
- Do not include items not explicitly required by attribute conditions (e.g., f, x).
- Verify that each required item is packed exactly once.
- Ensure no duplicates are added beyond required quantities.
- If environment feedback contradicts this logic, prioritize real-time observations over pre-defined rules.

Current observations and environment feedback always override this skill.