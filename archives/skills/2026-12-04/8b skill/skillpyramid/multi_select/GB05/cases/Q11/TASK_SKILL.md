# Gift Wrap & Courier Box Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-Driven Gift Packaging: Pack exactly one unit of each required shelf item based on order attributes (birthday, member, first_order, gift_wrap, courier) and seal the box.

## Possible Strategies
1. Evaluate order attributes: birthday=false, member=true, first_order=false, gift_wrap=true, courier=true
2. Apply courier-specific rules: require d (Tasting sample), f (Extra cushioning pad), and x (Brand sticker)
3. Add member-specific item: x (Brand sticker) when member=true
4. Verify no unneeded items are included (e.g., y=Coaster excluded for gift_wrap=true)

## Retrieved Lessons
- From gift-box-packing-policy-for-courier: d, f, x are required for courier=true
- From gift-box-packing-profile-02: x added when member=true
- From gift-box-packing-rules: y excluded for gift_wrap=true (confirmed in R01)

## Execution Checklist
1. Check order attributes: birthday=false, member=true, first_order=false, gift_wrap=true, courier=true
2. Pack d (Tasting sample) - required for courier=true
3. Pack f (Extra cushioning pad) - required for courier=true
4. Pack x (Brand sticker) - required for member=true
5. Confirm box contains exactly [d, f, x] with no extras
6. Call seal() when box contains exactly one unit of each required item

## Cautions
- Ensure no unneeded items are included (e.g., y=Coaster excluded for gift_wrap=true)
- Verify items are required based on at most two attributes
- Reserve one call to finish with seal()

Current observations and environment feedback always override this skill.