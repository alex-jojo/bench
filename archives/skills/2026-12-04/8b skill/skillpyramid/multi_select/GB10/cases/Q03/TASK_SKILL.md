# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects and packs exactly one unit of each required shelf item based on order attributes, then seals the box following fixed packing policies.

## Possible Strategies
1. Evaluate order attributes: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
2. Apply conditional inclusion rules from historical patterns:
   - birthday → include "c" (Birthday card)
   - member → include "x" (Brand sticker)
   - first_order → include "b" (Cookies) and "d" (Tasting sample)
3. Pack one unit of each required item
4. Seal the box when it contains exactly the required items

## Retrieved Lessons
- **Conditional Item Inclusion**: Items are included based on attribute-value combinations. Birthday requires "c", member requires "x", first_order requires "b" and "d".
- **No Gift Wrap/Courier**: Since gift_wrap and courier are false, items like "a" (Tea), "e" (Ribbon), "f" (Cushioning pad), and "y" (Coaster) are excluded.
- **Overlap Handling**: Items required by multiple attributes (e.g., "b" for both first_order and gift_wrap) are only included once.

## Execution Checklist
- **Verify Attributes**: Confirm birthday, member, and first_order are true.
- **Pack Required Items**:
  - Call `pack("c")` for Birthday card
  - Call `pack("x")` for Brand sticker
  - Call `pack("b")` for Cookies (required by first_order)
  - Call `pack("d")` for Tasting sample (required by first_order)
- **Seal the Box**: After packing all required items, call `seal()` to finalize.

## Cautions
- Assumes attribute-item relationships from historical patterns; may require adjustment for new attribute combinations.
- No unneeded items should be included. Double-check the box contents before sealing.
- If additional items appear in the box, adjust the packing list accordingly.

Current observations and environment feedback always override this skill.