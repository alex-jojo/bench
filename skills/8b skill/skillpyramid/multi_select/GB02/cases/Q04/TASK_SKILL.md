# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes like first_order, member, and gift_wrap, then seal the box with exactly those items.

## Possible Strategies
1. Check order attributes: first_order=true, member=true, birthday=false, gift_wrap=false, courier=false
2. Apply conditional rules from retrieved skills:
   - For first_order=true: pack Tea (a) and Cookies (b)
   - For member=true: reinforce inclusion of Tea (a) and Cookies (b)
   - For gift_wrap=false: exclude Decorative ribbon (e) and related items
   - For non-birthday: exclude Birthday card (c)
3. Verify no extra items (x, y, d, f) are included
4. Seal when box contains exactly required items

## Retrieved Lessons
- From conditional-item-inclusion: 
  - gift_wrap=true → include e (Decorative ribbon)
  - birthday=true → include c (Birthday card)
  - first_order=true or member=true → include a (Tea) and b (Cookies)
- From multi-select-gb02-r15: 
  - member=true and first_order=false → include a (Tea) and b (Cookies)
- From multi-select-gb02-r12: 
  - first_order=true → include a (Tea) and b (Cookies)

## Execution Checklist
1. Check order attributes: first_order=true, member=true, birthday=false, gift_wrap=false, courier=false
2. Pack item a (Tea) - 1 unit
3. Pack item b (Cookies) - 1 unit
4. Verify box contains only [a, b]
5. Call seal() when box has exactly these items

## Cautions
- Assumes fixed policy rules not explicitly stated in context
- Does not include items like d (Tasting sample), f (Cushioning pad), x (Brand sticker), or y (Coaster)
- Requires confirmation that no other items are added to the box
- Sealing must occur after exactly one unit of each required item is packed

Current observations and environment feedback always override this skill.