# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required based on order attributes and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Use attribute-based rules to identify required items:
   - Birthday card (c) if birthday is true
   - Decorative ribbon (e) and Coaster (y) if gift_wrap is true
   - Brand sticker (x) if member is true
   - Tasting sample (d) if gift_wrap is true
2. Pack one unit of each required item
3. Seal the box with no extraneous items

## Retrieved Lessons
- Apply confirmed rules: birthday card (c) requires birthday true, decorative ribbon (e) and coaster (y) require gift_wrap true, brand sticker (x) requires member true, tasting sample (d) requires gift_wrap true
- Avoid assumptions: Do not include items based on name similarity to attributes
- Verify requirements: Confirm all items against attribute conditions

## Execution Checklist
- Check order attributes: birthday=true, gift_wrap=true, member=true
- Pack exactly these items: c (Birthday card), d (Tasting sample), e (Decorative ribbon), x (Brand sticker), y (Coaster)
- Reserve one call to seal the box
- Ensure no other items are included in the final box

## Cautions
- Do not add items based on partial condition matches
- Verify all required items are included
- Confirm no extra items are packed
- Use the available tools: pack(item) for required items, seal() to finalize

Current observations and environment feedback always override this skill.