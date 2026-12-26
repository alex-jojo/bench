# Gift Box Attribute-Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes (birthday, gift_wrap, member) using conditional logic. This skill integrates attribute-based rules from historical data while maintaining core item requirements.

## Possible Strategies
1. **Core Items**: Always include a (Tea) and b (Cookies) as foundational components.
2. **Birthday Condition**: Add c (Birthday card) when birthday is true.
3. **Gift Wrap Condition**: Add d (Tasting sample), e (Decorative ribbon), and f (Extra cushioning pad) when gift_wrap is true.
4. **Member Condition**: Confirm a (Tea) is included when member is true (already covered by core items).
5. **Sealing**: Finalize the box only when it contains precisely the required items with no extras.

## Retrieved Lessons
- **Core Requirements**: a (Tea) and b (Cookies) are always required (from attribute-driven-item-inclusion).
- **Gift Wrap Rules**: When gift_wrap is true, include d, e, and f (from multi-select-gb03-r08 and r11).
- **Birthday Rule**: When birthday is true, include c (from multi-select-gb03-r11 and r19).
- **Member Rule**: a (Tea) is required when member is true (from multi-select-gb03-r09).

## Execution Checklist
- **Verify Attributes**: Confirm birthday=true, gift_wrap=true, member=true.
- **Pack Core Items**: 
  - Call `pack(a)` for Tea (required always)
  - Call `pack(b)` for Cookies (required always)
- **Conditional Items**:
  - Call `pack(c)` for Birthday card (birthday=true)
  - Call `pack(d)` for Tasting sample (gift_wrap=true)
  - Call `pack(e)` for Decorative ribbon (gift_wrap=true)
  - Call `pack(f)` for Extra cushioning pad (gift_wrap=true)
- **Validate Box**:
  - Ensure no unneeded items (e.g., y=Coaster) are included
  - Confirm exactly one unit of each required item
- **Seal Box**: Call `seal()` only when the box contains precisely a, b, c, d, e, f with no extras.

## Cautions
- **Unresolved Uncertainty**: 
  - Item e (Decorative ribbon) may be required for gift_wrap, but its inclusion was omitted in some historical failures (R09, R19).
  - Item y (Coaster) was included in some profiles without reward, suggesting it may be unneeded.
- **Attribute Conflicts**: 
  - Ensure no item is packed based on multiple conflicting attribute rules.
  - Verify that all required items are included even if not explicitly tied to attributes (e.g., core items a and b).
- **Sealing Condition**: 
  - Do not call `seal()` until the box contains exactly the required items (a, b, c, d, e, f) with no extras.
  - Reserve one call to finish (total 12 calls allowed).

Current observations and environment feedback always override this skill.