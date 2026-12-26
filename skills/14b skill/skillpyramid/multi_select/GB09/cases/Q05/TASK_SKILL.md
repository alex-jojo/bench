# Gift Box Packing Policy Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items based on order attributes (birthday, gift_wrap, member, first_order, courier) using policy rules derived from historical records and retrieved skills.

## Possible Strategies
1. Evaluate each shelf item against the five order attributes using policy rules from retrieved skills
2. Prioritize items explicitly tied to confirmed attributes (birthday, gift_wrap, first_order)
3. Apply courier cushioning rule only when courier delivery is requested
4. Avoid items not explicitly required by the current attribute combination

## Retrieved Lessons
- **multi-select-gb09-r04**: Confirmed that when first_order is false, items a (Tea) and b (Cookies) are required
- **multi-select-gb09-r08**: Established that gift_wrap: true requires item e (Decorative ribbon)
- **multi-select-gb09-r16**: Demonstrated that birthday: true requires item c (Birthday card)

## Execution Checklist
1. Confirm order attributes: birthday=true, gift_wrap=true, member=true, first_order=false, courier=false
2. Pack item a (Tea) - required when first_order=false (per r04)
3. Pack item b (Cookies) - required when first_order=false (per r04)
4. Pack item c (Birthday card) - required when birthday=true (per r04)
5. Pack item e (Decorative ribbon) - required when gift_wrap=true (per r08)
6. Skip item f (Extra cushioning pad) - courier=false (per r04)
7. Avoid items d, x, y - no explicit requirement in current attribute combination
8. Seal box when exactly one unit of a, b, c, e are present

## Cautions
- Do not assume item requirements based on names (e.g., "Birthday card" ≠ birthday: true)
- Courier delivery status (courier: false) excludes item f
- Member status (true) has no confirmed item requirements in retrieved skills
- First_order=false explicitly requires items a and b (contrary to intuitive expectations)
- Always verify against policy rules rather than naming conventions

Current observations and environment feedback always override this skill.