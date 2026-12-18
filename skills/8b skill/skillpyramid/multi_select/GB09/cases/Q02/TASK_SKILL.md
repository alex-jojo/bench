# Gift Box Packing for First Order Birthday

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order birthday gift box and seal the box according to the fixed packing policy.

## Possible Strategies
1. Verify birthday=true and first_order=true attributes
2. Pack required items: 
   - Birthday card (c) for birthday=true
   - Cookies (b) and Tea (a) for first_order=true
3. Avoid adding unneeded items (e.g., gift_wrap=false excludes ribbon/e, coaster/y)
4. Seal the box after confirming exact item counts

## Retrieved Lessons
- Birthday card (c) is required when birthday=true (confirmed in R03, R10, R14)
- Cookies (b) and Tea (a) are required when first_order=true (confirmed in R02, R05, R08, R15)
- Gift wrapping items (e/y) require gift_wrap=true which is false here
- No need for cushioning (f), brand sticker (x), or tasting sample (d) with current attributes

## Execution Checklist
- Check birthday=true and first_order=true in order attributes
- Call pack("c") for birthday card
- Call pack("b") for cookies
- Call pack("a") for tea
- Confirm box contains exactly [c, b, a] before calling seal()
- Reserve one call for seal() as required by completion policy

## Cautions
- Do not add items beyond a, b, c even if they appear on the shelf
- Verify the box contains exactly three items before sealing
- Avoid assuming requirements based on item names; follow explicit attribute rules
- Use the remaining 12 calls efficiently to pack and seal

Current observations and environment feedback always override this skill.