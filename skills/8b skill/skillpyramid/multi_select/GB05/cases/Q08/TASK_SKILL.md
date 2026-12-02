# Gift Box Attribute-Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply attribute-driven item inclusion logic to pack exactly one unit of each required shelf item for gift wrapping, considering birthday, first_order, and gift_wrap attributes.

## Possible Strategies
1. Evaluate order attributes: birthday=true, first_order=true, gift_wrap=true
2. Use attribute-to-item-mapping for:
   - Birthday (true) → require item c (Birthday card), e (Decorative ribbon)
   - First_order (true) → require item d (Tasting sample)
   - Gift_wrap (true) → confirm decorative ribbon (e) is needed
3. Exclude items not required by any attribute combination
4. Seal only when box contains exactly required items

## Retrieved Lessons
- From gift-box-packing-conditional: When gift_wrap and birthday are true, include items from attribute-to-item-mapping (c, e)
- From gift-box-packing-rules: Birthday=true requires items c and e; first_order=true requires item d
- From gift-box-packing-profile-06: Exclude items x (Brand sticker) when member=false and y (Coaster) when gift_wrap=false
- From gift-packing-rules-profile-24: Only include items explicitly required by attribute combinations

## Execution Checklist
1. Confirm order attributes: birthday=true, first_order=true, gift_wrap=true
2. Pack item c (Birthday card) - required for birthday
3. Pack item e (Decorative ribbon) - required for birthday and gift wrapping
4. Pack item d (Tasting sample) - required for first_order
5. Verify box contains only items c, e, d (no extras, no omissions)
6. Call seal() when box contains exactly one unit of each required item

## Cautions
- Do not include items not explicitly required by attribute combinations
- Reserve final seal call to ensure exact item count
- Verify no unneeded items (like x, y, f) are included
- Follow the 12-call limit strictly

Current observations and environment feedback always override this skill.