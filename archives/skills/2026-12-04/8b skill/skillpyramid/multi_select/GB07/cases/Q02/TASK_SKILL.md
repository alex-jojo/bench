# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with `birthday` and `first_order` attributes set to true, then seal the box.

## Possible Strategies
1. **Identify Required Items**: 
   - **Item c (Birthday card)**: Required when `birthday` is true (confirmed in R12 and R13).
   - **Item b (Cookies)**: Required when `first_order` is true (observed in R03 and R18).
   - **Item a (Tea)**: Required when `first_order` is true (observed in R03 and R18, despite `member` being false).
   - **Items d, e, f, x, y**: Never required for this profile (confirmed in R12, R13, and R03).

2. **Packing Procedure**:
   - Use `pack(item)` for each required item (a, b, c).
   - Reserve one call for `seal()` to ensure the box contains exactly the required items.

## Retrieved Lessons
- **Item c (Birthday card)**: Mandatory for `birthday` = true (R12, R13).
- **Item b (Cookies)**: Mandatory for `first_order` = true (R03, R18).
- **Item a (Tea)**: Mandatory for `first_order` = true (R03, R18).
- **Items d, e, f, x, y**: Excluded in all tested profiles with `birthday` and `first_order` = true.

## Execution Checklist
- **State Check 1**: Confirm `birthday` = true and `first_order` = true in the order attributes.
- **Action 1**: Call `pack("a")` to add Tea (required for `first_order`).
- **Action 2**: Call `pack("b")` to add Cookies (required for `first_order`).
- **Action 3**: Call `pack("c")` to add Birthday card (required for `birthday`).
- **Final Action**: Call `seal()` only after confirming the box contains exactly `a`, `b`, and `c` with no extras.

## Cautions
- **No Extra Items**: Avoid packing items d, e, f, x, y as they are never required for this profile.
- **Call Reservation**: Ensure at least one call remains for `seal()` to validate the box contents.
- **Attribute Dependency**: `member` and `courier` are irrelevant for this profile; focus solely on `birthday` and `first_order`.

Current observations and environment feedback always override this skill.