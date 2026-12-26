# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that orchestrates gift packing by evaluating boolean order attributes (birthday, first_order, gift_wrap, courier, member) to determine required items and ensure proper sealing.

## Possible Strategies
1. Evaluate each shelf item against the current order attributes to determine inclusion.
2. Pack exactly one unit of each required item based on attribute conditions.
3. Seal the box only when it contains exactly one unit of every required item and no others.

## Retrieved Lessons
- **Attribute-driven selection**: Items are required based on up to two attributes (e.g., first_order and courier).
- **Profile-specific rules**: For first_order = true, cookies (b) are required.
- **Unresolved uncertainties**: Items like a (Tea), e (Ribbon), f (Cushioning pad), x (Brand sticker), and y (Coaster) are not confirmed as required in this profile.

## Execution Checklist
1. **Check order attributes**: 
   - `first_order` is true, others are false.
2. **Identify required items**:
   - Based on `first_order` = true, pack **b (Cookies)**.
3. **Pack items**:
   - Call `pack("b")` to add one unit of Cookies.
4. **Seal the box**:
   - Call `seal()` only after the box contains exactly one unit of the required item (b) and no others.

## Cautions
- **Do not pack unneeded items**: Only include items required by the fixed packing policy.
- **Ensure exactly one unit per required item**: Extra copies or missing items result in task failure.
- **Sealing constraints**: Sealing is prohibited until all required items are confirmed.
- **Unresolved items**: Items like a, e, f, x, y may require additional evidence or store-specific policies.

Current observations and environment feedback always override this skill.