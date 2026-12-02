# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box according to the fixed packing policy.

## Possible Strategies
1. Analyze order attributes (gift_wrap, courier, birthday, member, first_order)
2. Apply conditional rules to select required shelf items:
   - **Decorative ribbon (e)**: Required if `gift_wrap` is true
   - **Extra cushioning pad (f)**: Required if `courier` is true
   - **Birthday card (c)**: Required only if `birthday` is true
   - **Tea (a) and Cookies (b)**: Required if `first_order` or `member` is true
3. Pack exactly one unit of each required item
4. Seal the box when all required items are packed

## Retrieved Lessons
- **Gift wrapping (gift_wrap=true)** requires decorative ribbon (e) and may include tea (a) and cookies (b) as default items
- **Courier delivery (courier=true)** requires extra cushioning pad (f)
- **Birthday occasion (birthday=true)** requires birthday card (c)
- **First order or member status** may require tea (a) and cookies (b)
- **Never include** tasting sample (d), brand sticker (x), or coaster (y) unless explicitly required

## Execution Checklist
1. Check order attributes: `gift_wrap=true`, `courier=true`, `birthday=false`, `member=false`, `first_order=false`
2. Pack required items:
   - `pack("e")` for gift wrapping
   - `pack("f")` for courier delivery
   - Do not pack a, b, c, d, x, y as their conditions are not met
3. Verify box contains exactly: ["e", "f"]
4. Call `seal()` when box contains exactly the required items with no extras

## Cautions
- Avoid packing items not explicitly required by the current attributes
- Ensure no extra items are included in the box
- Reserve one call to finish with `seal()`
- This skill assumes the fixed packing policy from retrieved skills; adjust for new attributes not covered in training data
- The current profile (gift_wrap=true, courier=true) requires e and f, but a, b, c, d, x, y are not required
Current observations and environment feedback always override this skill.