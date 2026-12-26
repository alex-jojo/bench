# Gift Box Packing for Profile: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack exactly one unit of each required shelf item based on order attributes, then seal the box.

## Possible Strategies
1. Check order attributes: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
2. Use attribute-to-item mapping to determine required items:
   - birthday=true requires item c (Birthday card)
   - member=true requires item x (Brand sticker)
   - first_order=true requires item b (Cookies)
   - gift_wrap=false excludes item e (Decorative ribbon) and y (Coaster)
3. Pack exactly one unit of each required item
4. Seal the box with no extra items

## Retrieved Lessons
- From gift-box-packing-profile-02: Member status adds brand sticker (item x) to required items
- From gift-box-packing-rules: Birthday status requires birthday card (item c)
- From multi-select-gb05-r15: First order status requires cookies (item b)
- From gift-box-packing-profile-06: Gift wrap=false excludes decorative ribbon (item e) and coaster (item y)
- From gift-box-packing-conditional: Ensure no items are added beyond mapped requirements

## Execution Checklist
- Confirm order attributes: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
- Verify required items: [a, b, c, x] (Tea, Cookies, Birthday card, Brand sticker)
- Pack each required item exactly once using pack(item) calls
- Reserve one call to seal() when box contains exactly the required items
- Ensure no unneeded items (e, y, d, f) are included

## Cautions
- Do not add extra units or items beyond the required list
- Verify seal() is called only when all required items are present
- Avoid including items excluded by gift_wrap=false (e, y)
- Confirm member status adds brand sticker (item x) as a profile-specific requirement

Current observations and environment feedback always override this skill.