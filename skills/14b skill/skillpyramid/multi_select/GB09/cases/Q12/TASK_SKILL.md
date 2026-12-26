# Pack Courier First Order Items

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift box items for courier delivery on a customer's first order, ensuring exactly one unit of each required item with no extras.

## Possible Strategies
1. Evaluate order attributes (courier: true, first_order: true)
2. Use retrieved skills to determine required items:
   - [reuse skill: pack-extra-cushioning-pad-for-courier] for courier delivery
   - [reuse skill: multi-select-gb09-r16] for first_order requirements
3. Pack required items a (Tea), b (Cookies), and f (Extra cushioning pad)
4. Seal box only when all required items are present with no extras

## Retrieved Lessons
- **pack-extra-cushioning-pad-for-courier**: Courier delivery requires item f (Extra cushioning pad)
- **multi-select-gb09-r16**: First_order true requires items a (Tea) and b (Cookies)
- **multi-select-gb09-r07**: Avoid untested items (d, e, x, y) without explicit evidence
- **multi-select-gb09-r06**: Birthday attribute not active, so item c (Birthday card) is excluded

## Execution Checklist
1. Confirm order attributes: courier=true, first_order=true
2. Pack item a (Tea) using `pack("a")`
3. Pack item b (Cookies) using `pack("b")`
4. Pack item f (Extra cushioning pad) using `pack("f")`
5. Verify box contains exactly [a, b, f] with no duplicates or extras
6. Call `seal()` when all required items are present

## Cautions
- Do not assume item requirements based on names; verify through attribute evaluation
- Only include items explicitly indicated by order attributes and retrieved skills
- Avoid items d, e, x, y as they were unrewarded in historical attempts for this profile
- Courier cushioning (item f) is required regardless of other attributes

Current observations and environment feedback always override this skill.