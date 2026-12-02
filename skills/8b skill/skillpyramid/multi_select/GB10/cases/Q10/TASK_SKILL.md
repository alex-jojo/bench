# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and conditional rules, then seal the box following fixed policy rules.

## Possible Strategies
1. Evaluate order attributes (birthday, member, courier)
2. Apply conditional inclusion rules from the shared skill
3. Pack one unit of each required item
4. Seal the box when it contains exactly the required items

## Retrieved Lessons
- Use conditional-item-inclusion skill to determine required items based on:
  - birthday → include c (Birthday card)
  - member → include x (Brand sticker)
  - courier → include f (Extra cushioning pad) and y (Coaster)
  - gift_wrap (false in this case) → no additional items
  - first_order (false) → no additional items
- Always include a (Tea) and b (Cookies) regardless of attributes
- Never include d (Tasting sample) or e (Decorative ribbon) when gift_wrap is false

## Execution Checklist
- Check order attributes: birthday=true, member=true, courier=true, gift_wrap=false
- Pack required items in any order:
  - pack(a) - Tea (always required)
  - pack(b) - Cookies (always required)
  - pack(c) - Birthday card (birthday=true)
  - pack(x) - Brand sticker (member=true)
  - pack(f) - Extra cushioning pad (courier=true)
  - pack(y) - Coaster (courier=true)
- Verify box contains exactly [a, b, c, x, f, y]
- Call seal() when box contains exactly these items and no others

## Cautions
- Do not include d (Tasting sample) or e (Decorative ribbon) as gift_wrap is false
- Ensure no extra items are packed (maximum 6 items)
- Reserve one call to seal the box
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.