# Gift Wrap Box Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift wrapping based on order attributes and execute precise packing steps to seal the box.

## Possible Strategies
1. Use gift_wrap attribute to trigger required items (d, e, a, b)
2. Apply fixed rules from multi-select-gb06-r08 and multi-select-gb06-r20
3. Ensure no extra items are included
4. Reserve final call for sealing

## Retrieved Lessons
- From gift-wrap-decorative-ribbon: Always pack item e (Decorative ribbon) when gift_wrap is true
- From multi-select-gb06-r08: Pack item d (Tasting sample) when gift_wrap is true
- From multi-select-gb06-r20: Pack items a (Tea) and b (Cookies) when gift_wrap is true
- From multi-select-gb06-r15: Avoid packing items when their conditions (member, courier, birthday) are false

## Execution Checklist
- **Check gift_wrap status**: True (current profile)
- **Pack item e (Decorative ribbon)**: Required for gift wrapping
- **Pack item d (Tasting sample)**: Required for gift wrapping
- **Pack item a (Tea)**: Required for gift wrapping
- **Pack item b (Cookies)**: Required for gift wrapping
- **Verify no other items** (c, f, x, y) are included
- **Seal box** after confirming exactly these four items

## Cautions
- Do not include items not explicitly required by gift_wrap rules
- Avoid extra units of any item
- Reserve one call for sealing
- Monitor for potential conflicts with other attributes (member, courier, birthday) that might require additional items

Current observations and environment feedback always override this skill.