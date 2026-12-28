# Attribute-Driven Gift Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes when gift wrapping is enabled.

## Possible Strategies
Evaluate each shelf item against order attributes to determine if it is required for packing. Gift wrapping (true) indicates items for presentation, while other attributes may influence additional requirements.

## Retrieved Lessons
- **attribute-driven-gift-packing-policy**: Defines fixed rules for selecting items based on order attributes.
- **multi-select-gb08-r14**: Highlights that items like a, b, d, f are required for specific profiles, but this profile does not match those conditions.
- **multi-select-gb08-r12**: Indicates that items like a, b, e are required for first_order: true and gift_wrap: true, but this profile does not meet those conditions.

## Execution Checklist
1. **Check order attributes**: 
   - birthday: false
   - member: false
   - first_order: false
   - gift_wrap: true
   - courier: false
2. **Determine required items**:
   - **e (Decorative ribbon)**: Required when gift_wrap is true.
   - All other items are not required based on current attributes.
3. **Pack** the required item(s):
   - Call `pack("e")` to add one unit of the decorative ribbon.
4. **Seal** the box after confirming exactly one unit of each required item and no extras:
   - Call `seal()` once the box contains only the required item.

## Cautions
- Assumes fixed packing policy; does not account for environment-specific variations.
- If the sealed box contains unexpected items, re-evaluate the order attributes and policy.
- Ensure no extra items are packed beyond the required ones.