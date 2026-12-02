# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift boxes based on order attributes and profile rules, then pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Evaluate order attributes: birthday=true, first_order=true, gift_wrap=false, courier=false, member=false
2. Apply conditional-item-inclusion rules:
   - Always include: a (Tea), b (Cookies)
   - Include c (Birthday card) when birthday=true
   - Include d (Tasting sample) when first_order=true
3. Pack exactly one unit of each required item
4. Seal the box when it contains only required items

## Retrieved Lessons
- From conditional-item-inclusion: 
  - a and b are always required
  - c required when birthday=true
  - d required when first_order=true
- From multi-select-gb10-r18: 
  - first_order=true adds b and d
  - birthday=true adds c
- From multi-select-gb10-r12: 
  - a and b are unconditional requirements

## Execution Checklist
- Check order attributes: birthday=true, first_order=true
- Pack item a (Tea)
- Pack item b (Cookies)
- Pack item c (Birthday card) [birthday=true]
- Pack item d (Tasting sample) [first_order=true]
- Confirm box contains exactly [a, b, c, d]
- Call seal() when box is complete

## Cautions
- Do not add items outside required list
- Verify no extras or omissions before sealing
- Reserve one call for sealing (total 5 calls)
- Items cannot be removed once packed

Current observations and environment feedback always override this skill.