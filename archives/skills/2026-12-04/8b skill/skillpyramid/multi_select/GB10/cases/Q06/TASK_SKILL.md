# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping based on order attributes, pack exactly one unit of each required item, and seal the box with no extras.

## Possible Strategies
1. Evaluate order attributes: gift_wrap=true, member=true, birthday=false, first_order=false, courier=false
2. Apply conditional rules from conditional-item-inclusion skill:
   - gift_wrap=true requires a (Tea), b (Cookies), e (Ribbon), f (Cushioning pad)
   - member=true requires x (Brand sticker)
3. Verify no conflicting exclusions (e.g., gift_wrap=true keeps e/x included)
4. Pack each required item once using pack(item) calls
5. Seal the box when containing exactly the required items

## Retrieved Lessons
- Use conditional-item-inclusion logic for attribute-based item selection
- Member status adds brand sticker (x) when gift wrapping
- Gift wrap requires tea (a), cookies (b), ribbon (e), and cushioning (f)
- No exclusions apply since gift_wrap is true

## Execution Checklist
- Confirm gift_wrap=true and member=true in order attributes
- Pack a (Tea) - required for gift wrapping
- Pack b (Cookies) - required for gift wrapping
- Pack e (Ribbon) - required for gift wrapping
- Pack f (Cushioning pad) - required for gift wrapping
- Pack x (Brand sticker) - required for members with gift wrap
- Verify box contains exactly [a,b,e,f,x] before sealing
- Call seal() when box contains exactly one unit of each required item and no others

## Cautions
- Ensure no extra items are added beyond required list
- Verify member status triggers brand sticker inclusion
- Confirm gift_wrap conditions keep ribbon and sticker included
- Reserve one call to seal after confirming correct contents
- Avoid packing items not in the conditional requirements list

Current observations and environment feedback always override this skill.