# Gift Box Attribute-Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply attribute-driven item inclusion logic to pack exactly one unit of each required shelf item for a gift box based on order attributes.

## Possible Strategies
1. Evaluate order attributes: birthday=true, gift_wrap=true, member=true, first_order=false, courier=false
2. Apply core inclusion rules:
   - Birthday cards (c) required for birthday=true (R07)
   - Decorative ribbon (e) required for birthday=true and gift_wrap=true (R07, R01)
   - Brand sticker (x) added for member=true (R02)
3. Exclude items not required by attributes:
   - Tasting sample (d) excluded as courier=false (R03)
   - Extra cushioning (f) excluded as courier=false
   - Coaster (y) excluded for gift_wrap=false (R01)
4. Seal only when containing exactly c, e, x

## Retrieved Lessons
- From gift-box-packing-profile-02: Member=true requires brand sticker (x)
- From gift-box-packing-rules: Birthday=true requires birthday card (c) and decorative ribbon (e)
- From gift-box-packing-conditional: Gift_wrap=true with birthday=true requires decorative ribbon (e)
- From gift-box-packing-profile-06: Coaster (y) is never required for gift_wrap=false

## Execution Checklist
- Confirm birthday, gift_wrap, and member attributes are evaluated
- Pack one unit of birthday card (c) for birthday=true
- Pack one unit of decorative ribbon (e) for birthday=true and gift_wrap=true
- Add brand sticker (x) for member=true
- Verify no other items (a, b, d, f, y) are included
- Reserve one call to seal the box with exactly [c, e, x]

## Cautions
- Do not include tasting sample (d) or extra cushioning (f) when courier=false
- Exclude coaster (y) for gift_wrap=false
- Ensure no duplicates or omissions in the final box
- Verify all required items are included before sealing

Current observations and environment feedback always override this skill.