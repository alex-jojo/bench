# Conditional Gift Box Packing for First-Time Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for first-time customers (first_order: true) while applying conditional inclusion rules based on order attributes and historical patterns.

## Possible Strategies
1. Evaluate the order's first_order attribute to determine base item requirements.
2. Use conditional-item-inclusion to handle attribute-driven items (c, e, f).
3. Apply profile-specific rules for first_order: true, which may include a (Tea) and b (Cookies) even without member status.

## Retrieved Lessons
- **conditional-item-inclusion**: Manages c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) based on birthday, gift_wrap, and courier attributes.
- **multi-select-gb01-r13**: Packs a (Tea), b (Cookies), and d (Tasting sample) when first_order: true, regardless of other attributes.
- **multi-select-gb01-r03**: Confirms a (Tea) and b (Cookies) are required for specific profiles even without member status.

## Execution Checklist
1. Check if first_order: true in the order. If yes:
   - Pack **a (Tea)** and **b (Cookies)**.
   - Do not pack **d (Tasting sample)** unless gift_wrap: true (not applicable here).
2. Use conditional-item-inclusion to check for birthday, gift_wrap, or courier: true. In this case, none are true, so skip c, e, f.
3. Ensure no unneeded items (e.g., x, y) are added.
4. Seal the box only when exactly one unit of a and b are present.

## Cautions
- Do not assume item relevance based on names; strictly follow policy-defined conditions.
- Verify that first_order: true triggers a and b, even if member: false.
- Avoid packing d unless gift_wrap: true is explicitly true.
- Do not include x (Brand sticker) or y (Coaster) unless explicitly required.

Current observations and environment feedback always override this skill.