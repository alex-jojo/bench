# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, member, first_order) and seal the box.

## Possible Strategies
1. Identify required items using the attribute-driven policy.
2. Pack one unit of each required item.
3. Seal the box only after confirming all required items are packed and no extras are present.

## Retrieved Lessons
- **attribute-driven-gift-packing-policy**: Defines rules for selecting items based on order attributes.
- **multi-select-gb08-r03**: Confirms that member status and first_order trigger packing of tea, cookies, and brand sticker.
- **multi-select-gb08-r14**: Highlights that birthday status directly determines the inclusion of a birthday card.

## Execution Checklist
1. **Check order attributes**: birthday: true, member: true, first_order: true, courier: false, gift_wrap: false.
2. **Determine required items**:
   - Tea (a): required for first_order or member.
   - Cookies (b): required for first_order or member.
   - Birthday card (c): required for birthday: true.
   - Brand sticker (x): required for member: true.
3. **Pack items**:
   - Call `pack("a")`
   - Call `pack("b")`
   - Call `pack("c")`
   - Call `pack("x")`
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item (a, b, c, x) and no extras.

## Cautions
- Only pack items explicitly tied to order attributes (e.g., birthday card for birthday: true).
- Do not assume courier or gift_wrap affects packing unless explicitly stated in the policy.
- Ensure the sealed box contains exactly one unit of each required item and no additional items.
- Current observations and environment feedback always override this skill.