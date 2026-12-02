# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on customer order attributes (member, gift_wrap) and seal the box when complete.

## Possible Strategies
1. Evaluate order attributes (member, gift_wrap) to determine required items.
2. Pack each required item once.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **member** is true → pack **x** (Brand sticker).
- **gift_wrap** is true → pack **e** (Decorative ribbon).
- **member** or **first_order** → pack **a** (Tea).
- **gift_wrap** → pack **y** (Coaster) if applicable (but not required in this profile).
- **courier** → pack **d** (Tasting sample) or **f** (Extra cushioning pad) if applicable (not required here).

## Execution Checklist
1. **Check member status**: If true, pack **x** (Brand sticker).
2. **Check gift_wrap status**: If true, pack **e** (Decorative ribbon).
3. **Check member or first_order status**: If true, pack **a** (Tea).
4. **Verify box contains exactly one unit of each required item** (a, e, x).
5. **Call seal()** when the box meets the criteria.

## Cautions
- Only pack items explicitly required by the attributes.
- Do not add extra items beyond the required ones.
- Ensure sealing occurs only after verifying the box contains exactly one unit of each required item.
- Profile-specific rules (e.g., member + gift_wrap) may override general mappings.
- Current environment feedback always overrides this skill.