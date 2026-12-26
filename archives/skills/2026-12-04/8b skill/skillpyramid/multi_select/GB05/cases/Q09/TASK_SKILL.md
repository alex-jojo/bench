# Gift Box Packing with Attribute-Driven Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack exactly one unit of each required shelf item based on order attributes: birthday, courier, first_order, gift_wrap, and member.

## Possible Strategies
1. Evaluate attributes: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true
2. Use attribute-to-item mapping to determine required items:
   - birthday=true → c (Birthday card), e (Decorative ribbon)
   - courier=true → d (Tasting sample), f (Extra cushioning pad)
   - member=true → x (Brand sticker)
   - gift_wrap=true maintains standard wrapping items
3. Verify no unneeded items are included (exclude y=Coaster for gift_wrap=false, but gift_wrap=true here)
4. Seal when box contains exactly required items

## Retrieved Lessons
- From gift-box-packing-rules: birthday=true requires c and e; courier=true requires d and f
- From gift-box-packing-profile-02: member=true adds x (Brand sticker)
- From gift-box-packing-policy-for-courier: courier=true includes d, f, and x
- From gift-box-packing-conditional: birthday and gift_wrap=true maintains standard wrapping items

## Execution Checklist
1. Confirm order attributes: birthday, courier, first_order, gift_wrap, member are all true
2. Pack one unit of each required item:
   - pack(c) - Birthday card (birthday=true)
   - pack(e) - Decorative ribbon (birthday=true)
   - pack(d) - Tasting sample (courier=true)
   - pack(f) - Extra cushioning pad (courier=true)
   - pack(x) - Brand sticker (member=true)
3. Verify box contains exactly [c, e, d, f, x] with no extras
4. Call seal() when box is complete

## Cautions
- Ensure no unneeded items are included (y=Coaster is excluded as gift_wrap=true)
- Verify items are required based on at most two attributes
- Reserve one call (seal()) for final step
- Double-check attribute-to-item mapping for any profile-specific adjustments

Current observations and environment feedback always override this skill.