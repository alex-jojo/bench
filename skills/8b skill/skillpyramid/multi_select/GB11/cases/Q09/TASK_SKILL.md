# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack items based on order attributes for a gift box, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Analyze order attributes: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true
2. Include birthday card (c) due to birthday=true
3. Add decorative ribbon (e) and tea (a), cookies (b) due to gift_wrap=true and first_order=true
4. Include tasting sample (d) due to courier=true and gift_wrap=true
5. Add extra cushioning pad (f) due to courier=true
6. Exclude coaster (y) as per historical patterns

## Retrieved Lessons
- When gift_wrap is true, include decorative ribbon (e), tea (a), cookies (b), and tasting sample (d)
- First_order=true requires tea (a) and cookies (b)
- Birthday=true necessitates birthday card (c)
- Courier=true adds tasting sample (d) and extra cushioning pad (f)
- Coaster (y) is excluded under gift_wrap=true conditions

## Execution Checklist
- Confirm box is empty before packing
- Pack item 'c' (Birthday card) first for birthday=true
- Add 'e' (Decorative ribbon) for gift_wrap=true
- Include 'a' (Tea) and 'b' (Cookies) for first_order=true
- Add 'd' (Tasting sample) for both courier=true and gift_wrap=true
- Include 'f' (Extra cushioning pad) for courier=true
- Verify no other items are present before sealing
- Reserve one call to seal the box

## Cautions
- Do not include item 'y' (Coaster) when gift_wrap is true
- Ensure no duplicate items are packed
- Validate all required items are included before sealing
- Adjust for attribute combinations that may trigger multiple inclusion rules
- The final box must contain exactly one unit of each required item and no others

Current observations and environment feedback always override this skill.