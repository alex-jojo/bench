# Gift Box Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift boxes based on order attributes (member=true, gift_wrap=true)

## Possible Strategies
1. Use attribute-driven rules from retrieved skills to identify required items
2. Combine member-specific requirements (Tea, Cookies, Tasting sample) with gift_wrap-specific requirements (Decorative ribbon)
3. Ensure no items are included that aren't explicitly required by active attributes

## Retrieved Lessons
- **attribute-driven-item-inclusion-schema**: Confirms conditional inclusion based on order attributes, with specific rules for member and gift_wrap attributes
- **multi-select-gb07-r04**: Shows that when member=true, items a (Tea), b (Cookies), and d (Tasting sample) are required
- **multi-select-gb07-r17**: Demonstrates that when gift_wrap=true, item e (Decorative ribbon) is required

## Execution Checklist
1. Verify order attributes: member=true and gift_wrap=true
2. Pack exactly one unit of each required item:
   - a (Tea) - required by member=true
   - b (Cookies) - required by member=true
   - d (Tasting sample) - required by member=true
   - e (Decorative ribbon) - required by gift_wrap=true
3. Ensure no other items are included (f, c, x, y, etc.)
4. Seal the box when all required items are included

## Cautions
- Strictly follow the packing policy limiting item inclusion to at most two attributes
- Avoid over-packing by verifying each item's required attributes
- Ensure sealing occurs only when all requirements are met
- Do not assume default inclusions beyond attribute-driven rules

Current observations and environment feedback always override this skill.