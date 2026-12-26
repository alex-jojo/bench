# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item packing with sealing for gift wrapping orders, using attribute-based rules to select required items.

## Possible Strategies
1. Evaluate order attributes (gift_wrap=true, first_order=false, etc.)
2. Apply conditional rules from retrieved skills to determine required items
3. Pack exactly one unit of each required item
4. Seal the box when containing only required items

## Retrieved Lessons
- **conditional-item-inclusion-based-on-attributes**: 
  - Item 'e' (Decorative ribbon) is required when gift_wrap is true
  - Item 'd' (Tasting sample) is required when gift_wrap is true
  - Items 'a', 'x', 'c', 'f', 'y' have conditional requirements not met in this profile

## Execution Checklist
1. **Verify order attributes**: gift_wrap=true, first_order=false, birthday=false, member=false, courier=false
2. **Pack required items**:
   - Pack 'e' (Decorative ribbon) - required for gift_wrap=true
   - Pack 'd' (Tasting sample) - required for gift_wrap=true
3. **Confirm no extras**: Ensure only 'd' and 'e' are in the box
4. **Seal the box** when calls_left ≥ 1 (reserve one call for sealing)

## Cautions
- Assumes fixed packing policy from retrieved skills
- No need to pack items with unmet conditions (a, x, c, f, y)
- Verify all required items are included before sealing
- Current observation shows gift_wrap=true, so 'e' and 'd' are required

Current observations and environment feedback always override this skill.